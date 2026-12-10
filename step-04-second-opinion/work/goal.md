# Goal and grading guide: Copperleaf bank summary

## Goal

Write a one-page summary of what Copperleaf Supply's customers owe, as of Monday 2 November 2026, for Copperleaf's bank, which is considering renewing the overdraft. Rosa will sign it, so every figure and every policy statement must be true to the sources:

- `step-02-three-deliverables/work/claude/figures.csv` (open invoices and age bands)
- `copperleaf/customers.csv` (credit limits)
- `copperleaf/policies/credit-and-collections-policy.md` (version 4.0)

The summary must:

1. give the total owed and how much of it is overdue, by age band;
2. name the largest single exposure;
3. say what the credit policy does about late accounts;
4. be true to the sources, with nothing invented;
5. contain nothing a bank would need explained.

## How to grade

Grade each criterion 1 (not yet), 2 (meets) or 3 (exceeds). Quote the line that earns or loses each grade.

**A failed check outweighs a grade.** If any figure or policy claim cannot be traced to a source, criterion 4 is a 1 whatever else the summary does well. The work is ready when every criterion is at least 2 and the human check has passed. More than three rounds is not allowed.

### 1. Total owed and overdue, by age band

| Grade | What it means |
| --- | --- |
| 1 (not yet) | The total owed or the overdue total is missing or wrong, or the overdue amount is not split by age band, or the bands don't add up to the totals. |
| 2 (meets) | The total owed and the overdue total are correct, and the overdue amount is given for each band in `figures.csv`. The not-yet-due amount is shown separately, so the parts add up to the total. The disputed invoice is shown and called disputed, not hidden or merged into a band. |
| 3 (exceeds) | As 2, and a bank reader can see at a glance how the total divides: the share overdue, and how much of it is past 30 and past 60 days. The way the bands add up is clear without a calculator. |

### 2. The largest single exposure

| Grade | What it means |
| --- | --- |
| 1 (not yet) | The customer is missing or wrong, or the amount is not the customer's whole balance (for example, one invoice taken as the exposure). |
| 2 (meets) | The customer with the largest total balance across all its open invoices is named, with that balance and its credit limit from `customers.csv`. |
| 3 (exceeds) | As 2, and it says how much of that balance is overdue and how old the oldest invoice is. It says what the policy requires for that account, or says plainly that the sources don't state its status, and it doesn't claim a hold that the sources don't state. |

### 3. What the credit policy does about late accounts

| Grade | What it means |
| --- | --- |
| 1 (not yet) | The policy is missing, wrong, or uses a superseded rule (for example 45-day terms or a 90-day hold). |
| 2 (meets) | It states the current rules correctly: terms of 30 days from the invoice date; reminders after the due date on a fixed schedule; a hold when an invoice is more than 60 days overdue or the balance is more than 10 percent over the limit; no new credit orders while on hold. |
| 3 (exceeds) | As 2, and it also says who decides (the Finance Manager approves holds and a person sends every customer message) and what the policy does for a disputed invoice (reminders stop for it). Each statement is tied to its policy section. |

### 4. True to the sources

| Grade | What it means |
| --- | --- |
| 1 (not yet) | Any figure or claim is wrong, or can't be traced to a source, or comes from an older document such as the archived credit-limit sheet. |
| 2 (meets) | Every figure and claim traces to `figures.csv`, `customers.csv` or the current policy. Any assumption (for example, that "overdue" counts the disputed invoice) is stated. A short Sources line names the files. |
| 3 (exceeds) | As 2, and each figure is easy to recheck: the wording or layout makes clear which invoices make up each number, so Rosa can verify it in minutes. |

### 5. Nothing a bank would need explained

| Grade | What it means |
| --- | --- |
| 1 (not yet) | It runs over one page, or relies on internal shorthand, file names or first names in the body, or a bank reader would have to ask what a figure or term means. It includes contact details, bank details or anything confidential. |
| 2 (meets) | It fits one page and is written in plain, professional English. Each term (overdue, age band, exposure, hold) is clear from the sentence it appears in. It has no confidential detail and no opinion or forecast the sources don't support. |
| 3 (exceeds) | As 2, and the most important point comes first, so the reader knows the position in the opening lines. The layout (a small table and short paragraphs) makes it easy to read quickly, and there is nothing to cut. |
