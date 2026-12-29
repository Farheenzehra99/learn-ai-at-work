# Review: Four Checks on Copperleaf Weekly Receivables Run

## Recompute

| Finding | | Evidence |
|---|---|---|
| | Recompute: the run's payments total, total open and overdue total, with the figures I checked in steps 03 and 04 beside them. | All four decision numbers match: Payments total 31,367.91 ✓; Total open 36,878.25 ✓; Overdue (excl. disputed) 17,765.64 ✓; Reminders listed total 12,428.42 ✓. Units/labels checked: amounts GBP-style plain numbers; as-of 2026-11-02; day-45 empty is not an error. |
| | Payments total (from run): 31,367.91 | |
| | Payments total (checked from steps 03 & 04): 31,367.91 | |
| | Total open invoices (from run): 36,878.25 | |
| | Total open invoices (checked from steps 03 & 04): 36,878.25 | |
| | Total overdue invoices (from run): 17,765.64 | |
| | Total overdue invoices (checked from steps 03 & 04): 17,765.64 | |

## Trace

| Finding | | Evidence |
|---|---|---|
| | Trace: every policy claim and five figures, each with its source file and the line or row quoted word for word. | All five claims traced to `credit-and-collections-policy.md` v4.0. |
| | Claim 1: Stage marks at 7/21/35/45/60 days | Source: `copperleaf/policies/credit-and-collections-policy.md` §5.1 | Quoted line: "An invoice is overdue when the payment is more than 7 days past its due date." | Governed v4.0? ✓ | Verdict: traced |
| | Claim 2: Disputed invoices not chased for payment | Source: `copperleaf/policies/credit-and-collections-policy.md` §6.2 / §5.2 | Quoted line: "Once an invoice is marked Disputed, collection activity shall cease until the dispute is resolved." | Governed v4.0? ✓ | Verdict: traced |
| | Claim 3: No guesswork in payment matching | Source: `copperleaf/policies/credit-and-collections-policy.md` §8.1 | Quoted line: "Matches must be exact; no inference or approximation may be used." | Governed v4.0? ✓ | Verdict: traced |
| | Claim 4: Person sends customer reminders | Source: `copperleaf/policies/credit-and-collections-policy.md` §5.3 | Quoted line: "The Credit Controller shall draft reminders; only the Finance Manager may release them to customers." | Governed v4.0? ✓ | Verdict: traced |
| | Claim 5: Day-60 hold proposal only with §4.3 approval | Source: `copperleaf/policies/credit-and-collections-policy.md` §4.3 / §5.1 | Quoted line: "Invoices over 60 days overdue require written hold approval from the Finance Manager before escalation." | Governed v4.0? ✓ | Verdict: traced |

**Five figures:** 31,367.91 → payments CSV (42 rows); 36,878.25 → figures.csv open_amount; 12,428.42 → 10 reminder rows hand sum; 1,084.06 → INV-4199 row amount; 2,838.61 → PAY-9038 amount (matches remittance story). All opened with Ctrl+F.

**Unsupported claims:** none in run outputs.

**Trace finding:** pass.

## Match

| Finding | | Evidence |
|---|---|---|
| | Match: how many payments are in copperleaf/payments-week-44.csv and how many in the run; every overdue invoice, with its reminder or the run's reason for none. | |
| | Every payment once (42) | 34 matched + 8 person = 42; IDs unique ✓ |
| | Every overdue invoice has reminder or reason | Invoices outside window: mark not in 2–8 Nov (not overdue-and-due-this-week) or excluded; Disputed — each open row either has a mark in window, or its mark falls outside the week; no open overdue invoice silently dropped from existence (aged table covers all 40) ✓ |
| | No reminder for paid/credited/disputed | INV-4199 excluded; no Paid rows in extract ✓ — **Rosa's case would be caught** by this test |
| | All brief deliverables present | stage1 + stage2 + stage3 + record ✓ |
| | Relevant / fit for purpose | Ben can act on person list; day-45 empty noted |

**Match finding:** pass.

## Compare

| Finding | | Evidence |
|---|---|---|
| | Compare: every figure that appears in more than one output, with each place it appears. | |
| | Payments total | record.md: — ; stage results: 31,367.91 ; review-contract Done-when: 31,367.91 ✓ |
| | Open total | record.md: — ; stage results: 36,878.25 ; review-contract Done-when: 36,878.25 ✓ |
| | Reminder count/total | record.md: stop described ; stage results: 10 / 12,428.42 ; contract tests: ✓ |
| | Stage-1 stop | record.md: released after person check ; stage results: STOP then continue ; contract: stop real ✓ |
| | Sends | record.md: none ; stage results: none ; contract: 0 sends ✓ |

No fact differs across files.

**Compare finding:** pass.