# Second Opinion — Independent Review

**Source:** ChatGPT (independent of the AI that wrote and graded the summary)  
**Files given:** `goal.md`, `bank-summary.md`, `credit-and-collections-policy.md`, `figures.csv`  
**Files not attached:**  `customers.csv` — see Findings 4 and 5.

**Prompt used:**
> You are a second reviewer, independent of the AI that wrote and graded this. Read goal.md and bank-summary.md. List anything that is wrong, unclear, missing or not supported by figures.csv or the policy. For each point, quote the line, say what is wrong and how sure you are. Don't rewrite the summary.

**Reviewer verdict:** # Independent Review: Copperleaf Bank Summary

## Overall Assessment

The summary is mostly accurate and well structured. The figures reconcile to the supplied CSV, and most policy statements match version 4.0.

However, I found one definite policy wording discrepancy, several points requiring qualification, and an important source-verification limitation.

## 1. Findings

### Finding 1 — The 60-day hold wording needs attention

**Quoted line (summary, line 37):**

> More than 60 days: the account is placed on hold.

**What is wrong:**

There is a distinction between two provisions in the policy:

- Section 4.1 says an account is placed on hold when an invoice is more than 60 days overdue.
- Section 5.1 lists the hold action at 60 days.

The summary reproduces the section 4.1 threshold but presents it as part of the reminder schedule. That does not accurately reproduce the schedule in section 5.1.

**Why it matters:**

A bank reader could understand that the policy's scheduled hold action occurs only after 60 days, whereas the schedule itself says 60 days.

**Confidence:** High.

---

### Finding 2 — Harbourline's credit limit cannot be independently verified

**Quoted line (summary, line 25):**

> against a credit limit of 25,000.

**What is wrong:**

The goal explicitly requires the credit limit to come from `customers.csv`.

That file was not among the supplied attachments. Consequently, I cannot independently confirm the 25,000 figure or establish that the current customer list was used rather than an older credit-limit document.

The policy itself confirms that `customers.csv` is the authoritative source (section 3.2).

**Confidence:** High that independent verification is currently impossible; unknown whether the actual figure is correct.

---

### Finding 3 — Harbourline's recorded account status is unverified

**Quoted line (summary, line 42):**

> The customer list records Harbourline's status as "Active - under review" and records no hold.

**What is wrong:**

This is another claim relying on the missing `customers.csv`.

The supplied policy establishes the hold approval process, but does not establish Harbourline's actual account status.

The summary should not be treated as independently verified on this point.

**Confidence:** High that the claim cannot be checked against the available evidence.

---

### Finding 4 — The final-notice responsibility is incomplete

**Quoted line (summary, line 39):**

> a person reads and sends every customer reminder; no tool sends them automatically (section 5.3).

**What is wrong:**

The statement is broadly correct, but does not fully establish who is responsible for sending the final notice.

Policy section 11 explicitly says:

- The Credit Controller drafts it.
- The Finance Manager signs and sends it.

The summary mentions that the final notice is signed by the Finance Manager (line 36), but does not explicitly say that the Finance Manager also sends it.

There is also a small difference between the summary's wording ("every customer reminder") and section 5.3's broader wording ("every customer message").

**Why it matters:**

The grading guide specifically requires who decides and who sends every customer message.

**Confidence:** High. This is an omission rather than an incorrect statement.

---

### Finding 5 — The Harbourline percentage is rounded without explanation

**Quoted line (summary, line 25):**

> 25% of everything owed

**What is wrong:**

Using the supplied figures:

- Harbourline balance: 10,211.79
- Total receivables: 40,048.40
- Actual proportion: approximately 25.50%.

The reported 25% is a reasonable approximation, but conventional rounding to the nearest whole number would produce 26%.

This is a small numerical presentation issue, not a material misstatement of the exposure.

**Confidence:** High about the calculation; medium about its materiality.

---

### Finding 6 — The policy's reminder schedule is not completely represented

**Quoted lines (summary, lines 33–36):**

> 7 days: a friendly reminder.

> 21 days: a second reminder, with a statement of the account.

> 35 days: a phone call to the customer's accounts contact.

> 45 days: a final notice, signed by the Finance Manager.

**What is missing:**

Section 5.2 also says that reminders must be checked against the ledger before sending and must not be sent for invoices that have been paid, credited or disputed.

The summary covers the disputed-invoice exception separately in line 40, but omits the paid and credited exceptions.

This is not necessarily a failure of the grading criteria, which do not demand every operational detail. However, it means the description is not a complete account of the reminder controls.

**Confidence:** High that these provisions are omitted; medium that their omission is material to a bank reader.

---

## 2. Numerical Verification Against figures.csv

I independently recalculated the amounts and invoice counts from the supplied CSV.

**Result: Figures reconcile.**

| Category | Summary | CSV verification |
|---|---:|---:|
| Not yet due | 19,521.96 | 19,521.96 |
| 1–30 days overdue | 12,722.96 | 12,722.96 |
| 31–60 days overdue | 5,304.66 | 5,304.66 |
| 61–90 days overdue | 1,414.76 | 1,414.76 |
| Disputed | 1,084.06 | 1,084.06 |
| Total | 40,048.40 | 40,048.40 |
| Total past due | 20,526.44 | 20,526.44 |

### Additional Checks

| Claim | Independent result |
|---|---|
| 43 open invoices | Correct |
| 25 not-yet-due invoices | Correct |
| 18 past-due invoices including disputed | Correct |
| 51% overdue | Correct when rounded |
| 7,803.48 more than 30 days overdue, including disputed | Correct |
| 1,414.76 more than 60 days overdue | Correct |
| Disputed invoice 33 days overdue | Correct |
| Harbourline balance 10,211.79 | Correct |
| Harbourline has five open invoices | Correct |
| Harbourline oldest invoice 72 days overdue | Correct |
| Harbourline has all five invoices overdue | Correct |

One particularly important check: the disputed invoice of 1,084.06 is correctly kept separate rather than merged into the 31–60-day band. It is also explicitly included in the overdue total.

This satisfies an important requirement in the grading guide.

---

## 3. Credit Policy Cross-Check

The following claims are supported by the supplied policy:

| Summary claim | Policy reference | Assessment |
|---|---|---|
| 30-day payment terms | 2.1 | Correct |
| Reminders at 7, 21, 35 and 45 days | 5.1 | Correct |
| Hold trigger above 60 days overdue | 4.1 | Correct |
| Hold trigger above 10% of credit limit | 4.1 | Correct |
| No new credit orders while on hold | 4.2 | Correct |
| Credit Controller proposes holds | 4.3 | Correct |
| Finance Manager approves holds | 4.3 | Correct |
| Finance Manager alone lifts holds | 4.4 | Correct |
| Disputed invoices stop receiving reminders | 6.2 | Correct |
| Other invoices on disputed accounts are still chased | 6.2 | Correct |
| People, not automated tools, send reminders | 5.3 | Correct |

The policy also confirms that the current terms replaced the old 45-day terms and that the old 90-day hold rule is superseded.

The summary correctly avoids both outdated rules.

---

## 4. Assessment Against the Five Grading Criteria

These are my independent assessments, not the original AI's grades.

| Criterion | My assessment | Reason |
|---|---:|---|
| 1. Total owed and overdue | 3 | All amounts and counts reconcile; disputed amount is separate and explained. |
| 2. Largest exposure | 2 | Customer and balance verified; credit limit and account status cannot be independently checked. |
| 3. Credit policy | 2 | Current policy is largely accurate, but responsibility and schedule wording need attention. |
| 4. True to sources | 2* | Figures reconcile, but two customer-list claims remain unverified. |
| 5. Bank readability | 3 | Clear structure, professional wording, concise presentation. |

*Criterion 4 is provisional. The grading guide says that an unsupported figure or claim must receive grade 1. The missing customer list prevents me from establishing whether those claims are unsupported or simply correct but not independently verifiable.*

---

## 5. Final Reviewer Verdict

**I would not give this summary unconditional approval yet.**

The most important outstanding issues are:

1. Resolve the 60-day versus more-than-60-day wording in the policy schedule.
2. Verify Harbourline's 25,000 credit limit against the current customer list.
3. Verify Harbourline's recorded account status and whether a hold exists.
4. Make the Finance Manager's responsibility for sending the final notice explicit.

The numerical calculations are sound. I found no incorrect receivables totals, age-band totals, invoice counts or Harbourline balance in the supplied figures.

### Source Limitation

`customers.csv` was not supplied, so I cannot complete the independent verification of the credit limit or account status.

The policy and summary files were available and checked.

### Confidence Assessment

- High confidence in numerical verification.
- High confidence in policy comparisons.
- Limited confidence only where the missing customer list prevents verification.

**I have deliberately not rewritten the summary or substituted proposed wording for the original.**