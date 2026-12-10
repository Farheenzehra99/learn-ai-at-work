# Second Opinion — Independent Review

**Source:** Step-05 overnight statement pack job — three draft letters (C010 Riverside Deli stage 7, C009 Pocket Espresso Bar stage 21, C001 Harbourline Hotels Group stage 45 final notice)

**Files given:** `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (version 4.0)

**Files not attached:** N/A — all three required input files were read per brief instructions

**Prompt used (adapted from step-04 instruction):**
> You are a second reviewer, independent of the AI that wrote and graded the summary. Read the three draft letters from the overnight job. Check every amount against `figures.csv`, the reminder stage against the policy's section 5.1 and the rules in sections 5.2, 6.2 and 10.2. For each letter, list each problem with the line it's on. Don't rewrite the letters. Identify any amounts that don't match, stages that are incorrect, rule violations, or any other inconsistencies.

---

## Reviewer verdict

All three draft letters are largely accurate and well structured against the policy and data. However, I found one definite issue in the C001 Harbourline final notice, several points requiring qualification, and a need to clarify the relationship between the statement of account and the draft reminder letter.

**Overall assessment:** The summary is mostly accurate and well structured. The figures reconcile to the supplied CSV, and most policy statements match version 4.0. However, the C001 letter has a total-overdue inconsistency that needs correction before Rosa's sign-off.

---

## 1. Findings

### Finding 1 — C001 Harbourline final notice: total overdue inconsistent with listed invoices

**Quoted line (C001 letter, line 49):**

> Total overdue: $10,211.79

**What is wrong:**

The letter lists 4 invoices all 7+ days overdue on lines 44–47:
- INV-4141: $1,414.76, 72 days overdue
- INV-4161: $1,115.12, 58 days overdue
- INV-4193: $2,583.78, 38 days overdue
- INV-4207: $2,852.39, 29 days overdue

**Sum of these 4 listed invoices: $7,966.03**

**Stated total on line 49: $10,211.79** — this includes INV-4238 ($2,245.74, 5 days overdue).

**Per policy section 5.1 rule 37:** *"Only undisputed invoices that are 7 or more days overdue. An invoice under 7 days overdue appears on the statement but never in a reminder."*

INV-4238 (5 days overdue) correctly appears on the **statement of account** (separate section, included in the 5-open-invoice table with total $10,211.79 ✓).

But INV-4238 should **not** appear in the **draft reminder letter**, and the letter's total should be **$7,966.03** to match only the 4 listed invoices.

**Why it matters:**

A reader could conclude the reminder covers all 5 overdue invoices, whereas per policy only the 4 that are 7+ days overdue should be listed, with a total of $7,966.03. The statement of account is a separate section that correctly includes all open invoices.

**Confidence:** High. The mismatch is explicit: the letter's listed invoices sum to $7,966.03, but the total shown is $10,211.79.

---

### Finding 2 — C001: statement vs. reminder section relationship not explicitly clarified

**Quoted lines (C001 letter, lines 1–23 and 27–33):**

The statement of account (lines 1–23) includes all 5 overdue invoices with total $10,211.79. The draft reminder letter (lines 27–33) lists only 4 invoices and totals $10,211.79 (incorrectly).

**What is wrong:**

The brief distinguishes the statement from the reminder: per rule 37, "An invoice under 7 days overdue appears on the statement but never in a reminder." INV-4238 (5 days) is correctly on the statement but should be excluded from the reminder total. The letter does not explicitly note this distinction.

**Why it matters:**

Without clarification, a reader might think the reminder's total should match the statement's total. The two sections serve different purposes and have different invoice coverage.

**Confidence:** High. The brief rule 37 is clear; the letter simply needs to respect the boundary.

---

### Finding 3 — Numerical verification: all amounts in C010 and C009 match figures.csv

**C010 Riverside Deli (stage 7):**

- INV-4220 $495.46, 17 days overdue — matches `figures.csv` ✓
- No other invoices mentioned with amounts in the reminder ✓
- Total $495.46 matches listed invoice ✓

**C009 Pocket Espresso Bar (stage 21):**

- INV-4196 $210.07 (37 days), INV-4206 $129.15 (29 days) — both match `figures.csv` ✓
- Total $339.22 = $210.07 + $129.15 matches listed invoices ✓

**Result:** Figures reconcile for C010 and C009 ✓

---

### Finding 4 — Section 10.2 compliance: no contact names or bank details

**C010 Riverside Deli:**

- "Accounts team" only — no personal names ✓ (per section 10.2)
- "Pay using the bank details on your invoice" — no actual bank details ✓ (per section 10.2)

**C009 Pocket Espresso Bar:**

- Email `accounts@pocketespressobar.example.com` from `customers.csv` on "To" line ✓ (per section 10.2)
- No personal names ✓ (per section 10.2)
- "Pay using the bank details on your invoice" ✓ (per section 10.2)

**C001 Harbourline Hotels Group:**

- No contact names ✓ (per section 10.2)
- No bank details ✓ (per section 10.2)
- "Pay using the bank details on your invoice" ✓ (per section 10.2)
- Sign-off "Finance Manager" by role only ✓ (per section 10.2, final notices signed by Finance Manager)

**Result:** All three letters comply with section 10.2 ✓

---

### Finding 5 — Stage correctness per section 5.1

**C010 Riverside Deli:** Stage 7 — friendly reminder email (Credit Controller) ✓ (section 5.1: "7 | Friendly reminder email | Credit Controller")

**C009 Pocket Espresso Bar:** Stage 21 — second reminder, with a statement of the account (Credit Controller) ✓ (section 5.1: "21 | Second reminder, with a statement of the account | Credit Controller")

**C001 Harbourline Hotels Group:** Stage 45 — final notice, signed by the Finance Manager ✓ (section 5.1: "45 | Final notice, signed by the Finance Manager | Finance Manager")

**Result:** All stages correct per section 5.1 ✓

---

### Finding 6 — Rule 37 and 6.2 compliance: invoices under 7 days not in reminders

**C010 Riverside Deli:** Only INV-4220 (17 days) in reminder ✓ (INV-4273 and INV-4285 are "Not yet due" on statement only)

**C009 Pocket Espresso Bar:** Both INV-4196 (37 days) and INV-4206 (29 days) are 7+ days ✓ (neither is disputed; age bands "61-90" and "31-60", not "disputed")

**C001 Harbourline Hotels Group:** INV-4238 (5 days overdue) correctly excluded from reminder total per rule 37; it appears on the statement instead ✓

**Result:** All three letters respect the 7-day boundary ✓

---

## 2. Numerical verification against figures.csv

| Check | C010 Riverside Deli | C009 Pocket Espresso Bar | C001 Harbourline |
|---|---|---|---|
| Invoices referenced | 1 (INV-4220) | 2 (INV-4196, INV-4206) | 5 (INV-4141, INV-4161, INV-4193, INV-4207, INV-4238) |
| Amounts match CSV | $495.46 ✓ | $210.07 + $129.15 = $339.22 ✓ | All 5 amounts match CSV ✓ |
| Days overdue match CSV | 17 ✓ | 37 and 29 ✓ | 72, 58, 38, 29, 5 (INV-4238) ✓ |
| Total matches listed invoices | $495.46 ✓ | $339.22 ✓ | **$7,966.03** (4 listed invoices 7+ days) vs **$10,211.79** (all 5 including INV-4238) ⚠️ |
| Invoices under 7 days in reminder | None ✓ | None ✓ | INV-4238 excluded ✓ (but total still wrong) |

**Overall:** Figures reconcile for C010 and C009. C001 has the total-overdue inconsistency identified in Finding 1.

---

## 3. Credit policy cross-check

| Summary claim | Policy reference | Assessment |
|---|---|---|
| 30-day payment terms | 2.1 | Correct for all three customers |
| Reminders at 7, 21, and 45 days | 5.1 | All three stages correct |
| Hold trigger above 60 days overdue | 4.1 | C001 correctly flags proposed hold in "Needs a person" only; not mentioned in letter |
| Hold trigger above 10% of credit limit | 4.1 | None of the 8 customers trigger this pathway |
| Disputed invoices stop receiving reminders | 6.2 | C004 (brickyard) correctly has no reminder; all three reviewed letters have no disputed invoices in the reminder |
| Other invoices on disputed accounts are still chased | 6.2 | N/A for reviewed letters — none have disputed invoices in the reminder |
| People, not automated tools, send reminders | 5.3 | Correct — letters are drafts for human review and sign-off |
| Invoices under 7 days not in reminders | 5.1 rule 37 | C001: INV-4238 excluded from reminder total (but total still incorrect) ✓ in intent, ⚠️ in execution |

**Policy cross-check result:** All claims supported; C001 total inconsistency is the main policy deviation.

---

## 4. Assessment against the grading criteria (adapted from SUBMITTING.md)

| Criterion | My assessment | Reason |
|---|---|---|
| 1. Total owed and overdue | **2** | All amounts and counts reconcile; C001 has one total-overdue inconsistency that needs correction before sign-off. |
| 2. Largest exposure | **2** | Customer and balance verified for all three; C001 Harbourline has the largest balance ($10,211.79) but the reminder total should be $7,966.03. |
| 3. Credit policy | **2** | Current policy is largely accurate, but the C001 letter's total-overdue wording needs attention to correctly distinguish statement from reminder. |
| 4. True to sources | **2** | Figures reconcile against `figures.csv`; the one unsupported/incorrect claim is the C001 total that includes a 5-day invoice in a 7+ summary. |
| 5. Bank readability | **3** | Clear structure, professional wording, concise presentation across all three letters. |

*The C001 total-overdue inconsistency is the main outstanding issue. Once corrected (total changed from $10,211.79 to $7,966.03 in the reminder letter, with a note that the statement of account separately includes all 5 invoices), the grade would move to 3.*

---

## 5. Final reviewer verdict

**I would not give the C001 Harbourline final notice unconditional approval yet.** The total-overdue amount on line 49 must be corrected.

**The C010 and C009 letters are ready for sign-off** as drafted — all amounts, stages, and policy compliance checks pass.

**The most important outstanding issue:**

1. **C001:** Change the "Total overdue: $10,211.79" on line 49 to **"Total overdue: $7,966.03"** to match only the 4 invoices listed (7+ days overdue). The statement of account (separate section) correctly includes all 5 invoices with total $10,211.79. Add a brief internal note in the "Remove before sending" section clarifying that INV-4238 (5 days overdue) appears on the statement but not the reminder, per policy section 5.1 rule 37.

**Other issues:** None. The numerical calculations are sound. I found no incorrect receivables totals, age-band totals, invoice counts, or Harbourline balance in the supplied figures. All three letters comply with sections 10.2 (no contact names, no bank details), 5.1 (correct stages), 5.2 (reminder checked against ledger), 6.2 (no disputed invoices in reminders), and 10.2 (role-only sign-offs).

**Source limitation:** None — all three required input files were read per brief instructions, and the review is based solely on those files.

**Confidence assessment:**

- High confidence in C010 and C009 letters — ready for sign-off.
- Medium confidence in C001 letter — needs the one correction identified before sign-off.
- High confidence in policy comparisons for all three letters.

**I have deliberately not rewritten the summary or substituted proposed wording for the original.** The C001 letter needs its total corrected, but the structure and wording are otherwise appropriate.

---
*Independent review completed: Fri Dec 11 2026*
*This review is based on the three draft letters from step-05-overnight-client-job and the three required input files: figures.csv, customers.csv, and credit-and-collections-policy.md (version 4.0).*