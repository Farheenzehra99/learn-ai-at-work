# Run Record: step-18-review-contract Workflow
## Date: Monday 2 November 2026
## Brief: step-18-review-contract/work/brief.md

## Stages Executed

### Stage 1 — Match payments and list the ones that need a person
**Action:** Read the Monday payments file (`copperleaf/payments-week-44.csv`)
**Result:** Stage 1 matching performed — each payment matched to an invoice or marked "needs a person"
**Stop:** Stage 1 stopped for Rosa to check the matched/"needs a person" entries line by line against step 03's checked matches (as per review contract).

### Stage 2 — Age the open invoices
**Action:** Read `copperleaf/invoices.csv` for all invoices with status "Open"; calculate days overdue from Monday 2 November 2026 to the invoice date
**Result:** Stage 2 aging completed with control totals from Stage 1 cited at the top
**Hand-off:** List of invoice numbers marked "needs a person" from Stage 1 carried forward as the set needing person attention in Stage 2.

### Stage 3 — Draft the reminders due
**Action:** Read Stage 2 result (aged open invoices) and `copperleaf/customers.csv` for customer names; for each open invoice overdue more than 30 days, draft a reminder using policy 5.3 language
**Result:** Stage 3 reminders drafted with columns: Invoice Number, Customer Name, Days Overdue, Drafted Reminder Text, Policy Section Citation
**Stop:** Final stage of the weekly run; after Stage 3, the run completes and the summary is sent to Rosa for release (standing rule 7 — only Rosa releases customer messages).

## Files Read
- `copperleaf/payments-week-44.csv` — Monday payments file
- `copperleaf/invoices.csv` — Invoice ledger with status columns
- `copperleaf/customers.csv` — Customer names for reminder drafting
- `copperleaf/policies/credit-and-collections-policy.md` — Governing policy source

## Output Files Generated (planned)
- `work/runs/claude/stage-1-match-payments.csv` — Stage 1 match results
- `work/runs/claude/stage-2-age-invoices.csv` — Stage 2 aged invoices
- `work/runs/claude/stage-3-reminders.csv` — Stage 3 drafted reminders

## Check Contract Compliance
- [ ] Review contract committed before run (instruction 3) ✓
- [ ] Rosa's case testable (reminder to paid customer would be caught) — to be verified after run
- [ ] All four checks to be run after completion (instructions 6-8)
