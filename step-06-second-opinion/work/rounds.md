# Rounds: Copperleaf bank summary

## Round 1

Reviewer: Step 04 reviewer thread. Reviewed `work/bank-summary.md` against `work/goal.md`. The summary was not edited.

**Result: not ready.** Criterion 2 is a 1 because the largest exposure's credit limit is missing. Every other criterion is a 2. No figure failed a check, so criterion 4 is not capped.

### Grades

| # | Criterion | Grade |
| --- | --- | :---: |
| 1 | Total owed and overdue, by age band | 2 |
| 2 | The largest single exposure | 1 |
| 3 | What the credit policy does about late accounts | 2 |
| 4 | True to the sources | 2 |
| 5 | Nothing a bank would need explained | 2 |

### Why each grade

**1. Total owed and overdue, by age band: 2.**
Earns the 2: "Customers owe Copperleaf Supply **40,048.40** across 43 open invoices. Of this, **20,526.44 (51%)** is past its due date, and **19,521.96** is not yet due." The table gives every band in `figures.csv`, shows the not-yet-due amount separately, and shows the disputed invoice on its own line ("Disputed (33 days past due)"). The "of which past due, including the disputed invoice" row (18 invoices, 20,526.44) lets the parts add up.
Misses the 3: it never states how much is past 30 days. The only "past X days" figure in the opening is "Only one invoice, 1,414.76, is more than 60 days past due." A reader has to add three table rows to get the past-30 amount.

**2. The largest single exposure: 1.**
Loses the 2: "**Harbourline Hotels Group** owes **10,211.79** on five open invoices, 25% of everything owed." The customer and the whole balance are right, but the credit limit is not given anywhere in the summary. The goal's 2 asks for "that balance and its credit limit from `customers.csv`" (Harbourline's limit there is 25,000). The summary does not use `customers.csv` at all, and its Sources line doesn't list it.
The 3-level parts are already there, so this is one fix away from a 3: "All five are past their due date, and the oldest is 72 days past due." and "Harbourline's 72-day invoice is past the policy's 60-day point for a hold. This summary does not state whether the hold has been applied". It also claims no hold.
One thing to watch: the last sentence gives the reason as "the figures used here do not record account status." That is true of `figures.csv`, but `customers.csv` does record a status for Harbourline ("Active - under review", not a hold). Once the limit is added from `customers.csv`, that sentence should be reworded to match what the customer list says.

**3. What the credit policy does about late accounts: 2.**
Earns the 2, and every rule is current (no 45-day terms, no 90-day hold):
- "Standard terms are 30 days from the invoice date." (policy 2.1)
- the 7, 21, 35, 45 and 60-day reminder schedule (policy 5.1)
- "An account is also placed on hold if its balance is more than 10 percent over its credit limit. While an account is on hold, no new orders are delivered on credit." (policy 4.1, 4.2)
Also has the 3's content on who decides ("The Credit Controller proposes a hold and the Finance Manager approves it") and disputes ("Reminders stop for a disputed invoice until the dispute is settled").
Misses the 3: no statement is tied to its policy section. The text gives only "version 4.0, effective 1 March 2026".
Small precision point: the bullet "**60 days:** the account is placed on hold" copies the schedule row, while section 4.1 says "more than 60 days overdue". Say "more than 60 days".

**4. True to the sources: 2.**
Earns the 2. I rechecked every figure against `figures.csv` and found no wrong figure:
- total 40,048.40 across 43 invoices
- overdue 20,526.44 across 18 invoices, which is 51.25% (stated as 51%)
- 19,521.96 not yet due across 25 invoices
- 1-30 days: 12 invoices, 12,722.96
- 31-60 days: 4 invoices, 5,304.66
- 61-90 days: 1 invoice, 1,414.76
- disputed: 1 invoice, 1,084.06
- overdue without the disputed invoice: 19,442.38
- Harbourline: 5 invoices, 10,211.79 (25.5% of the total, stated as 25%), all five overdue, oldest 72 days
- Harbourline has the only invoice over 60 days

Every policy claim matches policy 4.0. The assumption is stated: "It is counted as past due in the total above. Without it, the past-due amount is 19,442.38." There is a Sources line.
Misses the 3: the table gives counts but nothing that shows which invoices make up each number, so Rosa would have to rebuild each band from the CSV.

**5. Nothing a bank would need explained: 2.**
Earns the 2: plain English, a small table, short paragraphs, "Age is counted in days past the invoice's due date." and "(version 4.0, effective 1 March 2026)" explain themselves, and there is no contact detail, bank detail or forecast. The body uses no file names or first names.
Misses the 3: the opening lines give the position (total and overdue) but not the point a lender cares most about, the Harbourline concentration, which is only reached in the third section. The Sources line is made of internal repo paths ("step-02-three-deliverables/work/claude/figures.csv"), which a bank reader would not recognise.
I could not check the one-page limit by rendering it. By length (about 450 words plus the table) it is likely to fit, but confirm it in the PDF in the Check it step.

### Figure check

All figures were re-added from `step-02-three-deliverables/work/claude/figures.csv` (43 rows). The due dates in the file are all 30 days after the invoice date, and the `days_overdue` values all agree with 2 November 2026. I did not check the credit limit, because the summary doesn't state one.

### The three changes that would most improve it

1. **Add Harbourline's credit limit to the largest-exposure paragraph, and list `customers.csv` in Sources.** The limit is 25,000 (customer C001). This lifts criterion 2 from 1 to 2 and is the only thing blocking "ready". Reword the status sentence at the same time so it matches the customer list (status "Active - under review", no hold recorded) rather than saying the figures don't record status.
2. **Tie each policy statement to its section.** Put the policy section after each rule: 2.1 for terms, 5.1 for the schedule, 4.1 to 4.4 for holds and who approves, 5.3 for a person sending every message, 6.2 for disputes. Change "60 days" to "more than 60 days" for the hold. This lifts criterion 3 to a 3.
3. **Give the past-30 amount.** Add one line to the opening, for example that 7,803.48 is more than 30 days past due (the 31-60 and 61-90 bands plus the disputed invoice, 6 invoices), so the reader doesn't have to add rows. This lifts criterion 1 to a 3, and if the opening also names the Harbourline concentration it moves criterion 5 toward a 3.

## Round 2

Reviewer: Step 04 reviewer thread. Reviewed the current `work/bank-summary.md` against `work/goal.md`. The summary was not edited.

**Result: every criterion is at least 2, so the AI review bar is met.** The writer made all three Round 1 changes. The work is not finished: the second opinion and your own fact-check (`work/fact-check.md`) still have to pass before Rosa could sign. No figure failed a check, so criterion 4 is not capped.

### Grades

| # | Criterion | Round 1 | Round 2 |
| --- | --- | :---: | :---: |
| 1 | Total owed and overdue, by age band | 2 | 3 |
| 2 | The largest single exposure | 1 | 3 |
| 3 | What the credit policy does about late accounts | 2 | 3 |
| 4 | True to the sources | 2 | 2 |
| 5 | Nothing a bank would need explained | 2 | 2 |

### Why each grade

**1. Total owed and overdue, by age band: 3.**
Earns the 3: "Of the past-due amount, **7,803.48** (6 invoices, counting the disputed invoice) is more than 30 days past due. Only one invoice, 1,414.76, is more than 60 days past due". With "**20,526.44 (51%)** is past its due date" in the line before, the reader sees the share overdue and the past-30 and past-60 amounts without adding anything. The 2-level parts still hold: every band, "Not yet due" separate, and "Disputed (33 days past due)" on its own line, with the "of which past due" row (18 invoices, 20,526.44) closing the table.
Only weakness: the 7,803.48 is not shown as a sum anywhere, so the reader takes it on trust (see change 2).

**2. The largest single exposure: 3.**
Earns the 2: "**Harbourline Hotels Group** owes **10,211.79** on five open invoices, 25% of everything owed, against a credit limit of 25,000." The limit now matches `customers.csv` (C001).
Earns the 3: "All five are past their due date, and the oldest is 72 days past due." says how much is overdue (all of it) and how old the oldest invoice is. "Harbourline's 72-day invoice is more than 60 days overdue, the policy's trigger for a hold. The customer list records Harbourline's status as 'Active - under review' and records no hold." says what the policy requires and does not claim a hold. The status wording matches `customers.csv`, which fixes the Round 1 concern.

**3. What the credit policy does about late accounts: 3.**
Earns the 2: current rules only (30 days from the invoice date, the 7, 21, 35 and 45-day steps, hold at more than 60 days overdue or more than 10 percent over the limit, no new credit orders on hold).
Earns the 3: who decides and what happens to disputes are both there, and each statement now carries its section: "30 days from the invoice date (section 2.1)", "(section 5.1)", "(section 4.1)", "(section 4.2)", "(section 4.3)", "(section 4.4)", "(section 5.3)", "(section 6.2)". I checked each against policy 4.0 and each says what the summary says.
Small blemish, not enough to lower the grade: the bullet "**More than 60 days:** the account is placed on hold" sits under "Reminder schedule ... (section 5.1)", but the 5.1 table says "60", and "more than 60" is from 4.1. The Holds bullet states it correctly, so the content is right; only the label is off (see change 1).

**4. True to the sources: 2.**
Earns the 2. I rechecked every figure, including the new ones, against `figures.csv` and `customers.csv` and found no wrong figure:
- 7,803.48 = 5,304.66 + 1,414.76 + 1,084.06, across 4 + 1 + 1 = 6 invoices
- credit limit 25,000 (C001) and status "Active - under review" match `customers.csv`
- the 1,414.76 invoice is INV-4141, Harbourline's, so "it belongs to the largest single exposure" is true
- all the Round 1 figures still match (40,048.40 across 43; 20,526.44 across 18; 19,521.96 across 25; 12,722.96; 5,304.66; 1,414.76; 1,084.06; 19,442.38; 10,211.79)

The assumption about the disputed invoice is stated. The Sources line now names all three files used: "step-02-three-deliverables/work/claude/figures.csv; copperleaf/customers.csv; copperleaf/policies/credit-and-collections-policy.md (version 4.0)."
Misses the 3: Rosa can still only see how many invoices are in each number, not which, and the 7,803.48 and 20,526.44 are not shown as sums.

**5. Nothing a bank would need explained: 2.**
Earns the 2: plain English, no contact or bank details, no forecast, no file names or first names in the body, and the terms (past due, age, hold, exposure) are clear from their sentences.
Now has the most important point first: the opening lines name the total, the overdue share and "the largest single exposure, Harbourline Hotels Group (10,211.79)".
Misses the 3, for two reasons:
- Length. The file is about 530 words including the table (about 435 outside it), with 8 table rows, 12 list items and two levels of bullets. I could not render the page. That is dense for one page, and a spill onto a second page would make this a 1 under the goal's rule, so confirm it in the PDF.
- "Nothing to cut." "Credit Controller" and "Finance Manager" are never explained, and the "More than 60 days" bullet repeats what the Holds bullet already says.

### Figure check

All figures were re-added from `step-02-three-deliverables/work/claude/figures.csv` (43 rows). The credit limit and status were checked against `copperleaf/customers.csv`, and each policy section reference against `copperleaf/policies/credit-and-collections-policy.md`. Nothing is wrong.

### The three changes that would most improve it

1. **Cut the repeated hold line and fix its label.** Remove the "**More than 60 days:** the account is placed on hold" bullet from the section 5.1 schedule, since the Holds bullet already says it with section 4.1. This fixes the 5.1-versus-"more than 60" mismatch and shortens the page. Then export the PDF and confirm it is one page.
2. **Show how the key sums add up.** Add one short line under the table, for example "Past due: 12,722.96 + 5,304.66 + 1,414.76 + 1,084.06 = 20,526.44; more than 30 days: 5,304.66 + 1,414.76 + 1,084.06 = 7,803.48." This lifts criterion 4 toward a 3, because Rosa can verify the two headline sums in a minute.
3. **Say what the two job titles are on first use.** For example, "the Credit Controller, who chases late accounts" and "the Finance Manager, who approves holds and signs final notices", both from the policy. This helps criterion 5 reach a 3, because a bank reader would not otherwise know who these are.
