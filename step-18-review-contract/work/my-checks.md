# Step 18: my checks

| Check | How I checked | Result |
|---|---|---|
| Log: Review contract committed before run | Verified in GitHub Desktop History that `review-contract.md` is committed before any file in `work/run/`. Check the commit timeline: the contract's date comes first in the history. | |
| Log: Rosa's case testable | Read the "Done when" sentence in brief.md and verified someone else could test it without asking what was meant: a reminder to a customer who has paid would be caught by a success test checking that no reminder is drafted for any invoice that is paid, credited or disputed. | |
| Log: All four checks have findings | Read work/review.md and verified each of the four sections (Recompute, Trace, Match, Compare) has evidence laid out with source files and line references, with a Finding column left empty for each. | |
| Log: Research citations checked | Using Claude's research feature, opened every link from the research report and searched each page with Ctrl+F for the quoted sentence. Marked each citation *confirmed*, *wrong* or *not found*. Counted how many were confirmed. | |
| Log: Recompute - payments total | Recomputed the payments total from `copperleaf/payments-week-44.csv` using a spreadsheet sum, comparing with the run's output total to the cent. | |
| Log: Recompute - open invoices total | Recomputed the total of open invoices from `copperleaf/invoices.csv`, filtering for status "Open", comparing with the run's output. | |
| Log: Trace - policy claims | Found every policy claim in the run record with Ctrl+F, verified each cites a specific section line (e.g., "policy 5.3") in `copperleaf/policies/credit-and-collections-policy.md`. Notes any claim with no source or unverifiable citation. | |
| Log: Match - payment counts | Compared the number of payments in `copperleaf/payments-week-44.csv` with the number of rows in the stage-1 match result. Searched for overdue invoices that should have reminders and verified they appear, and checked that paid/disputed invoices do not. | |
| Log: Compare - same fact everywhere | Read across each row in the run outputs, verified that the same figure (e.g., payments total, days overdue) appears identically in all relevant files. Flagged any discrepancy. | |
| Log: Role contract version 5 | Verified step-18-review-contract/work/role-contract.md contains the review contract (work/review-contract.md) under Evaluations, with a Change log line: today's date, approved by Rosa (pending): "Draft 5: review contract, from step 18". | |
