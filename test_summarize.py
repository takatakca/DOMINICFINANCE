"""Tests for summarize.py and empty extractions, with synthetic data only."""
import contextlib
import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import extract
import summarize


def row(**kw):
    r = dict.fromkeys(extract.FIELDS, "")
    r.update(date="2026-01-15", category="Interac e-Transfer", direction="in",
             counterparty="JANE DOE", status="received", currency="CAD", thread_id="t")
    r.update(kw)
    return r


def summary(rows):
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "transactions.csv"
        with open(path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=extract.FIELDS)
            w.writeheader()
            w.writerows(rows)
        return summarize.main(path)


class Summary(unittest.TestCase):
    def test_transfer_without_amount_is_left_out_and_reported(self):
        text = summary([row(amount="10.00"), row(), row(direction="out", status="")])
        self.assertIn("| Received (from others) | 1 | $10.00 |", text)
        self.assertIn("| Sent (to others) | 0 | $0.00 |", text)
        self.assertIn("2 received or sent transfer notices with no amount", text)

    def test_copy_and_internal_without_amount(self):
        text = summary([row(status="copy of owner's outgoing transfer"),
                        row(direction="out", status="internal transfer between owner's accounts")])
        self.assertIn("1 incoming copies of transfers the owner sent ($0.00", text)

    def test_no_interac_rows(self):
        text = summary([row(category="Insurance", direction="", status="", amount="5.00")])
        self.assertNotIn("Last Interac notification", text)

    def test_empty_csv(self):
        self.assertIn("No financial events", summary([]))


class EmptyExtraction(unittest.TestCase):
    def test_writes_header_only_csv(self):
        with tempfile.TemporaryDirectory() as d:
            messages = Path(d) / "messages.json"
            messages.write_text(json.dumps([]))
            out = Path(d) / "out"
            argv = ["extract.py", str(messages), "--out", str(out)]
            with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(io.StringIO()):
                extract.main()
            header = (out / "transactions.csv").read_text().strip()
            self.assertEqual(header, ",".join(extract.FIELDS))


if __name__ == "__main__":
    unittest.main()
