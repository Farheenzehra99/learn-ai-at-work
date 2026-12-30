---
name: copperleaf-reminder-drafting
description: Use when drafting a payment reminder for an overdue Copperleaf invoice. Drafts only; never sends.
---

# Draft a Copperleaf payment reminder

This skill only drafts. It never sends anything.
Policy: copperleaf/policies/credit-and-collections-policy.md (section 5).

1. Check the invoice is still open and not disputed, using the latest
   figures and the ledger (copperleaf/invoices.csv). If it is paid,
   credited or disputed, stop: do not draft a reminder for it.
   (Policy 5.2, 6.2)
2. Work out the days overdue: the date the user gives, minus the invoice's
   due date.
3. Choose the stage from policy section 5.1:
   - 7 days: friendly reminder email — restored from v2 for practice rollback; policy unchanged.
   - 21 days: second reminder, with a statement of the account
   - 35 days: phone call to the accounts contact (note it for the Credit
     Controller; no letter)
   - 45 days: final notice, signed by the Finance Manager
   - 60 days: account hold (a proposal for the Finance Manager, not part
     of the reminder)
   If the days overdue fall between two stages, or the policy is unclear,
   say so and ask the user. Do not guess.
4. Draft the reminder in a polite, plain tone. Include the invoice number,
   the amount and the due date. Use the approved template if one is given;
   if not, say the wording still needs approval.
5. Put "DRAFT, NOT SENT" at the top of the draft.
6. Never send. Do not email, message or contact anyone. A person reads and
   sends every customer message. (Policy 5.3)
   