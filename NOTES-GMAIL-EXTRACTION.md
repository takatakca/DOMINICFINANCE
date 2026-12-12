# Gmail financial extraction — status notes

Public notes: no amounts, names or account numbers here by design. The full
figures are in the owner's private Google Drive folder
"DOMINICFINANCE — extraction financière Gmail (PRIVÉ)".

## 2026-12-12

**Status: extraction complete and verified; only code is published here.**

- Mailbox collection re-run end to end for 2025-10-12 → 2026-12-12: 36 result
  pages, 1,800 threads, 2,707 messages; 918 financial events extracted.
- The previous working copy (October run) was lost when the session moved to a
  new container before anything could be pushed; everything was rebuilt.
- Verification:
  - 8 unit tests pass (`python3 -m unittest test_extract`).
  - The published (sanitized) code produces output identical to the validated
    run once the private config is supplied (diff of SUMMARY.md: no change).
  - Drive folder and its 6 files checked: visibility PRIVATE, owner only.
- Fixes since the October report:
  - Interac "<owner> sent you $X" notices delivered to the owner's own mailbox
    are copies of outgoing transfers, not income; they were wrongly counted as
    money in. Now excluded (and covered by a test).
  - Transfers to the owner's second account are flagged internal.
  - Collection-agency notices: latest balance read from principal + interest.
  - A later payment receipt clears that creditor's open balance.
  - Quotes ("Devis", "Soumission") are no longer counted as debts.
  - Amount parser: no longer reads a date's year or a number glued to a date as
    an amount.

## Blockers / limits

1. **Repository is public** (`private: false`, checked 2026-12-12). Financial
   data must not be pushed here. If the owner makes it private, the data can be
   committed too; until then it stays in Drive only.
2. The Gmail connector cannot open attachments: invoices whose amount is only in
   a PDF/DOCX have a reference but no amount (listed in the Drive summary).
3. No Interac notification emails exist in the mailbox after 2026-05-09.
4. `main` contains unrelated notes from other tooling (Lovable app validation);
   this work lives on branch `claude/gmail-financial-extraction-t5qvy0`.

No email was sent, nothing was purchased, no account was reset.
