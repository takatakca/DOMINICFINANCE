# DOMINICFINANCE

Pipeline that turns the financial emails of a Gmail mailbox (invoices, receipts,
Interac e-Transfers, statements, collection notices, insurance, loans, taxes)
into one transactions table and a summary report.

**This repository is public, so it holds code only.** The extracted data, the
reports and the business-specific configuration are kept in the owner's private
Google Drive folder. See [NOTES-GMAIL-EXTRACTION.md](NOTES-GMAIL-EXTRACTION.md)
for the current status.

## Files

- `extract.py`: classifies messages, parses English and French amounts
  (`$1,234.56`, `1 234,56 $`), handles Interac notices (including copies of the
  owner's own outgoing transfers and transfers between the owner's accounts),
  reads collection-agency balances, and merges amounts read from full emails.
  One row per thread, so replies and forwards are not double-counted.
- `summarize.py`: builds `SUMMARY.md`: Interac totals by month and counterparty,
  client payments, open debts (each creditor once, at its latest notice, cleared
  by a later payment receipt), financing, and coverage gaps.
- `test_extract.py`: unit tests on synthetic data (`python3 -m unittest test_extract`).

## Run

Inputs are not in git (`.gitignore` blocks `*.json`, `*.csv`, `output/`, `data/`, `private/`):

- `gmail_messages.json`: Gmail connector `search_threads` results, flattened.
- `details.json`: amounts/status read from full emails, keyed by thread id.
- `config.json`: owner address, owner's Interac display name, internal-transfer
  names, entity patterns, readable sender names, extra category patterns,
  creditor grouping keys.

```sh
python3 extract.py gmail_messages.json --details details.json --config config.json --out output
python3 summarize.py output/transactions.csv --config config.json > output/SUMMARY.md
```
