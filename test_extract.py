"""Tests for extract.py with synthetic data only (no real emails)."""
import unittest

import extract as e


def msg(i, subject, sender="x@example.com", date="2026-01-15T10:00:00Z", snippet="", thread=None):
    return dict(id=i, threadId=thread or i, date=date, sender=sender, subject=subject,
                snippet=snippet, viewUrl="")


CFG = e.Config({"owner_email": "owner@example.com", "owner_interac_name": "OWNER NAME",
                "internal_transfer_names": ["Owner 2"]})


class ParseAmount(unittest.TestCase):
    def test_formats(self):
        cases = {
            "DUE 26/09/2024 $222.22": 222.22,            # date year is not an amount
            "ÉCHÉANCE 31/10/2024 $5678.90 Imprimer": 5678.90,
            "au montant de 12345.67$. Le": 12345.67,     # English decimal, trailing $
            "10 000,00 $": 10000.0,                      # French thousands + decimal
            "1 234,56 $": 1234.56,
            "$2,345.67": 2345.67,
            "ÉCHÉANCE 2022-03-21 456,78 $": 456.78,      # number glued to a date
            "Solde dû : 321.09$": 321.09,
        }
        for text, want in cases.items():
            self.assertEqual(e.parse_amount(text), want, text)

    def test_no_amount(self):
        self.assertIsNone(e.parse_amount("Facture 99 de Fournisseur"))


class Interac(unittest.TestCase):
    def test_owner_copy_is_not_income(self):
        m = msg("1", "Virement Interac : OWNER NAME vous a envoyé 300,00 $. Récupérez votre dépôt!",
                sender="notify@payments.interac.ca")
        rows = e.build([m], {}, CFG, "2025-01-01")
        self.assertEqual(rows[0]["status"], "copy of owner's outgoing transfer")

    def test_internal_and_outgoing(self):
        ms = [msg("1", "Interac e-Transfer: Owner 2 has accepted your transfer of $360.00",
                  sender="catch@payments.interac.ca"),
              msg("2", "Interac e-Transfer: Your $400.00 transfer to JANE DOE has been successfully deposited.",
                  sender="catch@payments.interac.ca")]
        rows = e.build(ms, {}, CFG, "2025-01-01")
        self.assertTrue(rows[0]["status"].startswith("internal"))
        self.assertEqual((rows[1]["direction"], rows[1]["counterparty"], rows[1]["amount"]),
                         ("out", "JANE DOE", 400.0))


class Documents(unittest.TestCase):
    def test_one_row_per_thread(self):
        ms = [msg("1", "Facture 12 de Fournisseur", thread="t"),
              msg("2", "Re: Facture 12 de Fournisseur", thread="t", date="2026-01-16T10:00:00Z")]
        self.assertEqual(len(e.build(ms, {}, CFG, "2025-01-01")), 1)

    def test_quote_and_receipt(self):
        ms = [msg("1", "Devis 1014 de Entretien X", sender="quickbooks@notification.intuit.com",
                  snippet="Total 7 654,32 $"),
              msg("2", "Reçu/Receipt payment de Fournisseur", sender="notification@txn.getjobber.com",
                  snippet="reçu pour votre payment au montant de $1111.11")]
        rows = e.build(ms, {}, CFG, "2025-01-01")
        self.assertEqual(rows[0]["category"], "Quotes / contracts")
        self.assertEqual(rows[1]["status"], "paid (receipt)")

    def test_collection_notice_balance(self):
        m = msg("1", "Avis de mesures de recouvrement", sender="recouvrement@debtcontrolagency.com",
                snippet="Montat Principal: 300.00 Intérêt: 45.67 Ceci est")
        self.assertEqual(e.build([m], {}, CFG, "2025-01-01")[0]["amount"], 345.67)

    def test_reviewed_email_keeps_blank_amount(self):
        m = msg("1", "Facture A-1", snippet="Je t'ai fait un rabais de 200$")
        rows = e.build([m], {"1": {"status": "amount in attachment"}}, CFG, "2025-01-01")
        self.assertEqual(rows[0]["amount"], "")


if __name__ == "__main__":
    unittest.main()
