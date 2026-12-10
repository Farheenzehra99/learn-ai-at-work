# Review of Three Draft Letters from Step-05 Overnight Job

**Context:** Review of draft letters before sign-off by Rosa (Finance Manager), checking every amount against `figures.csv`, reminder stage against policy section 5.1, and rules in sections 5.2, 6.2 and 10.2. Three letters reviewed representing the three reminder stages (7, 21, 45).

---

## ✅ C010 Riverside Dili (Stage 7 — friendly reminder)
**No problems found.**

- Amounts: INV-4220 $495.46, 17 days overdue — matches `figures.csv` ✓
- Stage: 7 friendly reminder per section 5.1 ✓
- Rule 37 (7+ days only in reminder): Only INV-4220 listed (17 days ≥ 7) ✓
- Total $495.46 matches listed invoice ✓
- Section 10.2 (no contact names): "Accounts team" only ✓
- Section 10.2 (no bank details): "Pay using the bank details on your invoice" ✓
- Section 5.2 (reminder checked against ledger): No paid/credited/disputed invoices ✓
- Section 6.2 (disputed invoices): None in reminder ✓
- Sign-off: "Credit Controller" by role only ✓
- No holds mentioned ✓

---

## ✅ C009 Pocket Espresso Bar (Stage 21 — second reminder with statement)
**No problems found.**

- Amounts: INV-4196 $210.07 (37 days), INV-4206 $129.15 (29 days) — both match `figures.csv` ✓
- Stage: 21-34 (second reminder with statement) per section 5.1 ✓
- Rule 37 (7+ days only): Both invoices 7+ days overdue ✓
- Total $339.22 = $210.07 + $129.15 matches listed invoices ✓
- Section 10.2 (email from `customers.csv`): `accounts@pocketespressobar.example.com` on "To" line ✓
- Section 10.2 (no bank details): "Pay using the bank details on your invoice" ✓
- Section 5.2 (reminder checked against ledger): No paid/credited/disputed invoices ✓
- Section 6.2 (disputed invoices): Neither invoice is disputed ✓
- Stage 21 letter format: "A statement of your account is attached" ✓
- "Credit Controller" signature by role only ✓
- No holds mentioned ✓

---

## ⚠️ C001 Harbourline Hotels Group (Stage 45 — final notice)
**1 problem identified on Line 49.**

**Problem:** Total overdue $10,211.79 inconsistent with listed invoices in the reminder.

- Letter lists 4 invoices all 7+ days overdue (lines 44–47):
  - INV-4141: $1,414.76, 72 days overdue
  - INV-4161: $1,115.12, 58 days overdue
  - INV-4193: $2,583.78, 38 days overdue
  - INV-4207: $2,852.39, 29 days overdue
- **Sum of these 4 listed invoices: $7,966.03**
- **Stated total on line 49: $10,211.79** — this includes INV-4238 ($2,245.74, 5 days overdue)
- **Per policy section 5.1 rule 37:** *"Only undisputed invoices that are 7 or more days overdue. An invoice under 7 days overdue appears on the statement but never in a reminder."*
- INV-4238 (5 days overdue) correctly appears on the **statement of account** (separate section, total $10,211.79 ✓)
- But INV-4238 should **not** appear in the **draft reminder letter**, and the letter's total should be **$7,966.03** to match only the 4 listed invoices

**Why this matters:** The draft reminder letter has an inconsistent total. The total $10,211.79 reflects all 5 overdue invoices (as in the statement of account), but per rule 37, only invoices 7+ days overdue should be listed in a reminder, and the total must match only the invoices listed within it. The statement of account is a separate section that correctly includes all open invoices.

---

## Key Takeaway

The draft reminder letters and the statement of account are separate sections with different requirements:

- **Statement of account:** Includes all open invoices; total reflects all open invoices (due or not)
- **Draft reminder:** Lists only invoices 7+ days overdue per policy section 5.1 rule 37; total must match only the invoices listed within the reminder

The inconsistency in C001's letter (total $10,211.79 including a 5-day-overdue invoice) would need to be corrected to $7,966.03 before Rosa's sign-off.

---
*Review completed: Fri Dec 11 2026*