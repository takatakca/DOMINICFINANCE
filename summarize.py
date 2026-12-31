#!/usr/bin/env python3
"""Build SUMMARY.md from transactions.csv (output of extract.py).

Usage: python3 summarize.py output/transactions.csv [--config config.json] > output/SUMMARY.md
"""
import collections
import csv
import re
import sys


def money(v):
    return f"${v:,.2f}"


# Creditors whose later notice supersedes earlier ones (one running balance).
# Configured privately: summarize.py --config config.json ("running_balance_keys").
RUNNING_BALANCE = {"telus", "revenu québec", "vidéotron", "primaco"}
ALIASES = set()  # creditor name fragments that identify one creditor (not a running balance)
SPLIT_KEYS = {}  # key -> (subkey if category starts with "Taxes", other subkey)


def norm_party(row):
    """Stable creditor key so repeated notices for one debt collapse to one line."""
    text = f"{row['counterparty']} {row['description']}".lower()
    if "telus" in text or "debt control" in text:
        return "telus"
    for key, (tax_key, other_key) in SPLIT_KEYS.items():
        # One creditor with two separate running balances (taxes vs. other).
        if key in text:
            return tax_key if row["category"].startswith("Taxes") else other_key
    for key in sorted(RUNNING_BALANCE | ALIASES, key=len, reverse=True):
        if key in text:
            return key
    return row["counterparty"].lower()


def main(path):
    rows = list(csv.DictReader(open(path)))
    for r in rows:
        r["amt"] = float(r["amount"]) if r["amount"] else None
    out = []
    p = out.append

    p("# Financial extraction from Gmail\n")
    if not rows:
        p("No financial events in this export.\n")
        return "\n".join(out)
    dates = sorted(r["date"] for r in rows)
    p(f"Period: {dates[0]} → {dates[-1]} · {len(rows)} financial events from "
      f"{len({r['thread_id'] for r in rows})} email threads\n")
    p("Amounts are in CAD. Each row in `transactions.csv` links back to the Gmail message.\n")

    # ---------- Interac ----------
    inter = [r for r in rows if r["category"] == "Interac e-Transfer"]
    internal = [r for r in inter if r["status"].startswith("internal")]
    copies = [r for r in inter if r["status"].startswith("copy of")]
    real_in = [r for r in inter if r["direction"] == "in" and r["status"] == "received"]
    real_out = [r for r in inter if r["direction"] == "out" and not r["status"].startswith("internal")]
    # A notice can lack an amount: leave it out of counts and totals, and say so.
    unpriced = [r for r in real_in + real_out if r["amt"] is None]
    real_in = [r for r in real_in if r["amt"] is not None]
    real_out = [r for r in real_out if r["amt"] is not None]
    tin, tout = sum(r["amt"] for r in real_in), sum(r["amt"] for r in real_out)
    p("## 1. Interac e-Transfers\n")
    p(f"| | Count | Total |\n|---|---:|---:|\n"
      f"| Received (from others) | {len(real_in)} | {money(tin)} |\n"
      f"| Sent (to others) | {len(real_out)} | {money(tout)} |\n"
      f"| **Net** | | **{money(tin - tout)}** |\n")
    if unpriced:
        p(f"Left out of the table: {len(unpriced)} received or sent transfer notices with no amount.\n")
    p(f"Not counted: {len(copies)} incoming copies of transfers the owner sent "
      f"({money(sum(r['amt'] or 0 for r in copies))}, already counted as sent), "
      f"{len(internal)} transfers between the owner's own accounts "
      f"({money(sum(r['amt'] or 0 for r in internal))}), and "
      f"{len([r for r in inter if r['status'] in ('pending', 'cancelled')])} pending/cancelled notices.\n")
    if inter:
        last = max(r["date"] for r in inter)
        p(f"Last Interac notification in the mailbox: {last}.\n")

    p("### By month\n\n| Month | Received | Sent | Net |\n|---|---:|---:|---:|")
    by_m = collections.defaultdict(lambda: [0.0, 0.0])
    for r in real_in:
        by_m[r["date"][:7]][0] += r["amt"]
    for r in real_out:
        by_m[r["date"][:7]][1] += r["amt"]
    for m in sorted(by_m):
        a, b = by_m[m]
        p(f"| {m} | {money(a)} | {money(b)} | {money(a - b)} |")
    p("")

    def top(rs, title):
        agg = collections.defaultdict(lambda: [0, 0.0])
        for r in rs:
            k = r["counterparty"].strip().title()
            agg[k][0] += 1
            agg[k][1] += r["amt"]
        p(f"### {title}\n\n| Counterparty | # | Total |\n|---|---:|---:|")
        for k, (n, v) in sorted(agg.items(), key=lambda kv: -kv[1][1])[:15]:
            p(f"| {k} | {n} | {money(v)} |")
        p("")

    top(real_in, "Top senders (money in)")
    top(real_out, "Top recipients (money out)")

    # ---------- Client revenue ----------
    sales = [r for r in rows if r["category"].startswith("Sales invoices")]
    p("## 2. Sales invoices & client payments\n")
    p("| Date | Client | Reference | Amount | Status |\n|---|---|---|---:|---|")
    for r in sales:
        p(f"| {r['date']} | {r['counterparty'][:40]} | {(r['reference'] or r['description'])[:45]} | "
          f"{money(r['amt']) if r['amt'] else '—'} | {r['status'][:100]} |")
    p("")

    # ---------- Obligations ----------
    p("## 3. Bills, debts & collections (latest notice per creditor)\n")
    owed = [r for r in rows if r["amt"] and r["direction"] != "in" and r["category"] in
            ("Collections / default", "Vendor invoices / statements", "Telecom / utilities",
             "Taxes / government", "Insurance")]
    by_party = {}
    for r in sorted(owed, key=lambda r: r["date"]):
        party = norm_party(r)
        key = party if party in RUNNING_BALANCE else (party, round(r["amt"], 2))
        by_party[key] = r
    # A payment receipt that is the creditor's newest notice clears the balance.
    by_party = {k: r for k, r in by_party.items() if not r["status"].lower().startswith("paid")}
    total = 0.0
    p("| Last notice | Creditor | Category | Amount | Status / note |\n|---|---|---|---:|---|")
    for r in sorted(by_party.values(), key=lambda r: -r["amt"]):
        total += r["amt"]
        p(f"| {r['date']} | {r['counterparty'][:40]} | {r['category']} | {money(r['amt'])} | "
          f"{(r['status'] or r['description'])[:110]} |")
    p(f"\nSum of the amounts above: **{money(total)}**. Some are bills that may since have "
      "been paid (Hydro, receipts); the status column says which are confirmed unpaid.\n")

    # ---------- Financing ----------
    fin = [r for r in rows if r["category"] == "Loans / financing" and r["status"]
           and not r["status"].startswith("not read")]
    if fin:
        p("## 4. Loans & financing (reviewed)\n")
        p("| Date | Party | Amount | Status |\n|---|---|---:|---|")
        for r in fin:
            p(f"| {r['date']} | {r['counterparty'][:40]} | "
              f"{(money(r['amt']) + (' ' + r['currency'] if r['currency'] != 'CAD' else '')) if r['amt'] else '—'} | "
              f"{r['status'][:110]} |")
        p("")

    # ---------- Coverage ----------
    p("## 5. Coverage and gaps\n")
    cats = collections.Counter(r["category"] for r in rows)
    with_amt = collections.Counter(r["category"] for r in rows if r["amt"])
    p("| Category | Events | With amount |\n|---|---:|---:|")
    for c, n in cats.most_common():
        p(f"| {c} | {n} | {with_amt[c]} |")
    att = [r for r in rows if not r["amt"] and r["category"] != "Interac e-Transfer"]
    confirmed = [r for r in att if re.search(r"attachment|PDF|DOCX", r["status"], re.I)]
    p(f"\n**{len(att)} documents have no amount here.** {len(confirmed)} were read in full and "
      "carry their amount only in a PDF/DOCX attachment (the Gmail connector cannot open "
      "attachments); the rest were filed from the subject and preview only. The biggest groups:\n")
    g = collections.Counter(r["counterparty"] for r in att)
    for k, n in g.most_common(15):
        p(f"- {k}: {n}")
    p("")
    return "\n".join(out)


if __name__ == "__main__":
    import argparse
    import json
    ap = argparse.ArgumentParser()
    ap.add_argument("transactions")
    ap.add_argument("--config")
    a = ap.parse_args()
    if a.config:
        c = json.load(open(a.config))
        RUNNING_BALANCE.update(c.get("running_balance_keys", []))
        SPLIT_KEYS.update({k: tuple(v) for k, v in c.get("split_balance_keys", {}).items()})
        for subkeys in SPLIT_KEYS.values():
            RUNNING_BALANCE.update(subkeys)
        ALIASES.update(c.get("creditor_aliases", []))
    print(main(a.transactions))
