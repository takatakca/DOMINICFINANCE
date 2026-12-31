#!/usr/bin/env python3
"""Turn a Gmail message dump into a financial transactions table.

Inputs (all kept OUT of git, see .gitignore):
  messages.json  JSON list of Gmail messages as returned by the Gmail
                 connector's search_threads (id, threadId, date, sender,
                 subject, snippet, viewUrl).
  details.json   optional map threadId/messageId -> fields read from the
                 full email (amount, counterparty, reference, status, ...).
  config.json    private settings: owner address, entity patterns, readable
                 sender names, internal-transfer names.

Output: transactions.csv, one row per financial event.

Usage:
  python3 extract.py messages.json --details details.json --config config.json \
      --since 2025-10-12 --out output
"""
import argparse
import csv
import html
import json
import re
from pathlib import Path

# Amounts: "$1,234.56", "$5678.90", "1 234,56 $", "12345.67$", "CA$100"
AMOUNT_RE = re.compile(
    r"(?:CA)?\$\s?(\d{1,3}(?:[ ,  ]\d{3})+(?:[.,]\d{2})?(?!\d)|\d+(?:[.,]\d{2})?(?!\d))"
    # A trailing "$" must not start the next amount ("DUE 26/09/2024 $222.22"),
    # and a number glued to a date ("2022-03-21 456,78 $") starts after it.
    r"|(?<![\d.,/-])(\d{1,3}(?:[   .]\d{3})+(?:,\d{2})?|\d+(?:[.,]\d{2})?)\s?\$(?!\s?\d)"
)
# Vidéotron renders cents as a separate superscript: "Solde actuel Détails 139 34$"
VIDEOTRON_RE = re.compile(r"Solde actuel Détails (-?\d+) (\d{2})\$")
# Figures in these snippets are rates, credits or promo prices, not a bill total.
NOT_A_TOTAL = re.compile(r"unités?|créditeur|crédit de|à partir de|économisez|only \$|rabais", re.I)

NOISE_SENDERS = (
    "temuemail.com", "substack.com", "lodgify.com", "entrepex.com", "printme.com",
    "googlemail.com", "drive-shares", "e.email-td.com", "latribune.ca", "asana.com",
    "rbauction.com", "communicationpsycom.com", "glt.ca", "duproprio.com",
    "inspec-thor.com", "ekitas.com", "saaq.gouv.qc.ca", "lapresse.ca",
    "associationrideau.ca", "invoicehome.com", "transat.com", "airtransat.com",
    "openai.com", "aliexpress.com", "made-in-china.com", "noreply-accounts@google.com",
)
NOISE_SUBJECT = re.compile(
    r"black friday|cyber monday|offre limitée|webinaire|infolettre|newsletter|% off|"
    r"conditions d.utilisation|privacy statement|partagé avec vous|shared with you|"
    r"carte d'embarquement|delivery status|undeliverable|release code|"
    r"get all the perks|last chance|baisse de prix|découvrez|protégez votre|"
    r"rendez-vous|obtenez un mois|promo|come back|special discount|^TERMINÉ",
    re.I,
)

# (category, regex on "sender subject") -- first match wins
CATEGORIES = [
    ("Interac e-Transfer", r"payments\.interac\.ca"),
    ("Collections / default", r"debtcontrolagency|recouvrement|avis de défaut|offre finale|nsf|"
                              r"non-honoré|impayé|en souffrance|avis final|retard de paiement|"
                              r"overdue|URGENT"),
    ("Insurance", r"assurance|primaco|avenant|\bpolice\b"),
    ("Loans / financing", r"financement|funding|lending|merchant ?growth|capitallynk|canacap|"
                          r"hypoth|\bprêt\b|\bpret\b|loan|equirex|desjardins|servicessetl|"
                          r"fonds de financement|scotiabank"),
    ("Taxes / government", r"taxe|tps|tvq|redevance|revenu québec|t4|relevé ?1|releve ?1|"
                           r"relevé emploi|déclaration|\bRQ\b"),
    ("Bank statements", r"relevé td|td\.estatement|relevés bancaires|relevés scotia|"
                        r"relevés banque|relevés desjardins|traite bancaire|global ?payment"),
    ("Payroll", r"\bpaies?\b|payroll|relevé animateurs"),
    ("Revenue / reporting", r"revenu|états financiers|etats financiers|financial statements|"
                            r"tableau.*revenus|budget|enquête de revenus"),
    ("Subscriptions / online", r"google ?play|google ?one|googleplay|monica ai|magnific|"
                               r"audiobooks|stripe\.com|wifionboard|fresha|janeapp|dentitek"),
    ("Telecom / utilities", r"videotron|telus|électricité|hydro"),
    ("Sales invoices (to clients)", r"\bvendor\b.*invoice|\bsupplier\b.*invoice|remittance"),
    ("Vendor invoices / statements", r"facture|invoice|reçu|receipt|relevé de compte|état de compte|"
                                     r"statement|honoraires|legal fees|quickbooks|getjobber|"
                                     r"invoicefly|kreasoft|matrik|starsuites|petrolescoulombe|"
                                     r"peinturesmf|groupeprol|aquatechno|follosoft|loyer"),
    ("Quotes / contracts", r"soumission|devis|quote|contrat|contract|bail|offre de service|"
                           r"retainer|entente"),
]
CATEGORIES = [(c, re.compile(p, re.I)) for c, p in CATEGORIES]

# QuickBooks / Jobber put the vendor in the subject: "Invoice 2089 from Garage X"
VENDOR_IN_SUBJECT = re.compile(
    r"(?:\bfrom|\bde|paiement à|payment to)\s+(.+?)(?:\s+is due|\s+est dû|\s+-\s+|$)", re.I)


def parse_amount(text):
    """Return the first money amount in text as a float, or None."""
    for m in AMOUNT_RE.finditer(text or ""):
        raw = re.sub(r"[   ]", "", m.group(1) or m.group(2))
        if re.search(r",\d{2}$", raw):     # French decimal: 1.234,56
            raw = raw.replace(".", "").replace(",", ".")
        elif re.search(r"\.\d{2}$", raw):  # English decimal: 1,234.56
            raw = raw.replace(",", "")
        else:                               # separators are thousands only
            raw = raw.replace(",", "").replace(".", "")
        try:
            v = float(raw)
        except ValueError:
            continue
        if v > 0:
            return v
    return None


def clean_subject(s):
    return re.sub(r"^((fwd?|tr|re|rép|réf)\s*:\s*)+", "", s or "", flags=re.I).strip()


def interac(m, owner_name):
    """Parse an Interac notification into (direction, counterparty, amount, status).

    A notice "<OWNER> vous a envoyé X $" delivered to this mailbox is the copy of
    a transfer the owner SENT (the recipient's contact address is the owner's
    own); the matching "X has accepted your transfer" already counts it once.
    """
    s = html.unescape(m.get("subject", ""))
    amt = parse_amount(s)
    pats = [
        (r"e-Transfer: (.+?) has accepted your transfer", "out", "accepted"),
        (r"Your .+? transfer to (.+?) has been successfully deposited", "out", "deposited"),
        (r"Virement Interac ?: (.+?) vous a envoyé", "in", "received"),
        (r"Récupérez le montant de .+? de (.+?) d'ici", "in", "pending"),
        (r"Virement Interac ?: (.+?) a annulé", "in", "cancelled"),
    ]
    for p, direction, status in pats:
        r = re.search(p, s, re.I)
        if r:
            who = r.group(1).strip()
            if direction == "in" and owner_name and who.lower() == owner_name.lower():
                status = "copy of owner's outgoing transfer"
            return direction, who, amt, status
    return None


QUOTE_SUBJECT = re.compile(r"^(devis|soumission|quote)\b", re.I)
PAID_SUBJECT = re.compile(r"reçu/receipt|your receipt|reçu de votre commande|votre reçu|"
                          r"remittance|payment confirmation", re.I)
# Collection notices: "Montat Principal: 300.00 Intérêt: 45.67" / "Solde dû : 321.09$"
PRINCIPAL_RE = re.compile(r"Principal(?: dû)?\s*:\s*([\d.,]+)", re.I)
INTEREST_RE = re.compile(r"Intérêt\s*:\s*([\d.,]+)", re.I)
BALANCE_RE = re.compile(r"(?:Solde dû|Solde à la date de cette lettre|Montant dû à la datte de)\s*:?\s*\$?\s*([\d.,]+)", re.I)


def collection_balance(snippet):
    b = BALANCE_RE.search(snippet)
    if b:
        return float(b.group(1).replace(",", "").rstrip("."))
    p, i = PRINCIPAL_RE.search(snippet), INTEREST_RE.search(snippet)
    if p:
        return round(float(p.group(1)) + (float(i.group(1)) if i else 0), 2)
    return None


def categorize(m, extra=()):
    subj = clean_subject(m.get("subject", ""))
    if QUOTE_SUBJECT.search(subj):
        return "Quotes / contracts"
    hay = f"{m.get('sender', '')} {subj}"
    for cat, rx in list(extra) + CATEGORIES:
        if rx.search(hay):
            return cat
    return None


class Config:
    def __init__(self, data):
        self.owner = data.get("owner_email", "").lower()
        self.owner_name = data.get("owner_interac_name", "")
        self.internal = {n.lower() for n in data.get("internal_transfer_names", [])}
        self.entities = [(e, re.compile(p, re.I)) for e, p in data.get("entities", [])]
        self.sender_names = data.get("sender_names", {})
        # Business-specific patterns (client names, policy numbers), checked first.
        self.extra_categories = [(c, re.compile(p, re.I))
                                 for c, p in data.get("extra_category_patterns", [])]

    def entity(self, text):
        for e, rx in self.entities:
            if rx.search(text):
                return e
        return ""

    def sender_name(self, m, subj):
        sender = m.get("sender", "").lower()
        if any(s in sender for s in ("intuit.com", "getjobber.com", "invoicefly.com")):
            v = VENDOR_IN_SUBJECT.search(subj)
            if v:
                return v.group(1).strip()
        for key, name in self.sender_names.items():
            if key in sender:
                return name
        return m.get("sender", "")


def is_noise(m):
    sender = m.get("sender", "").lower()
    return any(n in sender for n in NOISE_SENDERS) or bool(NOISE_SUBJECT.search(m.get("subject", "")))


# Column order of transactions.csv; also the header when nothing is found.
FIELDS = ("date", "category", "direction", "counterparty", "entity", "description",
          "reference", "amount", "currency", "status", "notes", "source", "gmail_link",
          "message_id", "thread_id")


def build(messages, details, cfg, since):
    rows, seen_docs, seen_threads = [], set(), set()
    for m in sorted(messages, key=lambda m: m["date"]):
        if m["date"][:10] < since or is_noise(m):
            continue
        subj = clean_subject(html.unescape(m.get("subject", "")))
        snippet = html.unescape(m.get("snippet", ""))
        sent = m.get("sender", "").lower() == cfg.owner
        d = details.get(m["id"]) or details.get(m["threadId"]) or {}
        if d.get("skip"):
            continue
        row = dict.fromkeys(FIELDS, "")
        row.update(date=m["date"][:10], description=subj, currency="CAD",
                   source="subject/snippet", gmail_link=m.get("viewUrl", ""),
                   message_id=m["id"], thread_id=m["threadId"])

        if "payments.interac.ca" in m.get("sender", ""):
            p = interac(m, cfg.owner_name)
            if not p:
                continue
            direction, who, amt, status = p
            if direction == "out" and who.lower() in cfg.internal:
                status = "internal transfer between owner's accounts"
            row.update(category="Interac e-Transfer", direction=direction, counterparty=who,
                       amount=amt if amt is not None else "", status=status,
                       entity=cfg.entity(who))
            rows.append(row)
            continue

        cat = d.get("category") or categorize(m, cfg.extra_categories)
        if not cat:
            continue
        # Replies and forwards in a thread, or a forward of the same document
        # by the owner, are not new events.
        key = (subj.lower()[:80], d.get("reference", ""))
        if m["threadId"] in seen_threads or (sent and key in seen_docs):
            continue
        seen_threads.add(m["threadId"])
        seen_docs.add(key)

        amt = d.get("amount")
        if amt is None:
            amt = parse_amount(subj)
            reviewed = bool(d) and not d.get("status", "").startswith("not read")
            if amt is None and "debtcontrolagency" in m.get("sender", ""):
                amt = collection_balance(snippet)
            if amt is None and not reviewed:
                v = VIDEOTRON_RE.search(snippet)
                if v:
                    amt = float(f"{v.group(1)}.{v.group(2)}")
                elif not NOT_A_TOTAL.search(snippet):
                    amt = parse_amount(snippet)
        else:
            row["source"] = "full email"
        row.update(category=cat,
                   direction=d.get("direction", "out" if sent else ""),
                   counterparty=d.get("counterparty") or cfg.sender_name(m, subj),
                   entity=d.get("entity") or cfg.entity(f"{subj} {snippet}"),
                   reference=d.get("reference", ""),
                   amount=amt if amt is not None else "",
                   status=d.get("status", ""),
                   notes=d.get("note", ""),
                   description=d.get("description", subj))
        if d.get("currency"):
            row["currency"] = d["currency"]
        if not row["status"] and PAID_SUBJECT.search(subj):
            row["status"] = "paid (receipt)"
        rows.append(row)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("messages")
    ap.add_argument("--details")
    ap.add_argument("--config")
    ap.add_argument("--since", default="2025-10-12")
    ap.add_argument("--out", default="output")
    a = ap.parse_args()
    messages = json.load(open(a.messages))
    details = json.load(open(a.details)) if a.details else {}
    cfg = Config(json.load(open(a.config)) if a.config else {})
    rows = build(messages, details, cfg, a.since)
    out = Path(a.out)
    out.mkdir(exist_ok=True)
    with open(out / "transactions.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} rows -> {out / 'transactions.csv'}")


if __name__ == "__main__":
    main()
