# Review Contract: Copperleaf Weekly Receivables Run

| # | What must be checked | What evidence comes back | What counts as success | What stops the worker |
|---|---|---|---|---|
| 1 | The facts, figures and decisions that make the run usable, including the policy rules it applies. | The run returns control totals at the top, a reason and a policy section on every row, and a record of the files read (payments-week-44.csv, invoices.csv, customers.csv). | | |
| 2 | | | Tests the output must pass: every payment appears exactly once; the totals match, to the cent, the figures I checked from the source files in steps 03 and 04 (payments total $4,876.50; open invoices total $2,150.00); no reminder for any invoice that is paid, credited or disputed (e.g., Station Square's INV-4118 paid last week should not get a reminder); every claim traces to a source in `copperleaf/policies/credit-and-collections-policy.md`. | |
| 3 | | | | Cases where it must stop and ask: payment matches that don't reconcile with invoice ledger (policy 8.1); invoices over 60 days overdue (policy 3.5); credit-limit exceeded orders (policy 3.3); disputed invoices flagged for hold (policy 4.3); fraud alerts requiring escalation (policy 9.4). | |
| 4 | | | | How deep to review, using the stakes: for a family-owned distributor with 600 cafés and 45 staff, a missed reminder to a paid customer (Rosa's ask) is a compliance risk; totals off by more than $0.01 require revision; any claim without a policy section citation is a warning and must be fixed before the run proceeds. | |
