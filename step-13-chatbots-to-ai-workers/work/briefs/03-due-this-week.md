# Brief 3: what falls due this week

## The brief

```text
From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.
```

**Input used:** `work/briefs/figures-corrected.csv` (step 04's `figures.csv` with Rosa's decisions applied; see `02-overdue.md`).

## The result

| Invoice | Customer | Amount open | Due date |
| --- | --- | --- | --- |
| INV-4247 | Bluebell Tea House | 50.50 | Wednesday 4 November 2026 |
| INV-4251 | Corner Cup Coffee Co. | 818.52 | Friday 6 November 2026 |
| **Total (2 invoices)** | | **869.02** | |

- Both ends of the week are included. Friday 6 is in; no open invoice is due on Monday 2.
- INV-4247 is part paid: 50.50 is what is left after Rosa applied PAY-9035 (50.49) to 100.99.

## The check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

## Claude's answer to the check

- **Files used:** not the step 04 `figures.csv` itself but the corrected copy. The unchanged step 04 file would show 100.99 for INV-4247 and a total of 919.51.
- **Sources:** invoice, customer, amount and due date are columns of `figures-corrected.csv`. The total is 50.50 + 818.52. The PAY-9035 amount comes from `rosas-decisions.md`.
- **Guesses:** none. Reading "from Monday 2 to Friday 6" as including both days is an interpretation. Claude had seen the Step 13 answer key, so agreement with it is not an independent check.
- **Files changed:** only this file was added.

This is the AI checking its own work. The person's check is logged in `work/my-checks.md`.
