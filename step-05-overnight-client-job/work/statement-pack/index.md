# Statement pack index

| Customer ID | Customer | Balance | Overdue (not in dispute) | In dispute | Oldest days overdue (undisputed) | Stage reached | Draft reminder | File name |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C001 | Harbourline Hotels Group | 10,211.79 | 10,211.79 | 0 | 72 | 60 or more (proposed hold only) | 45 (final notice) | C001-harbourline.md |
| C004 | Brickyard Bistro | 1,084.06 | 0 | 1,084.06 | - | None — only disputed overdue invoices | none | C004-brickyard.md |
| C005 | Morning Tide Coffee | 1,540.89 | 202.72 | 0 | 5 | none — under 7 days | none | C005-morningtide.md |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 0 | 37 | 21-34 (second reminder with statement) | 21 (second reminder) | C009-pocketespresso.md |
| C010 | Riverside Deli | 1,144.43 | 495.46 | 0 | 17 | 7-20 (friendly reminder) | 7 (friendly reminder) | C010-riversidedeli.md |
| C018 | Station Square Kiosks | 1,277.90 | 281.05 | 0 | 3 | none — under 7 days | none | C018-stationsquare.md |
| C025 | Fig & Honey Patisserie | 1,316.03 | 708.88 | 0 | 8 | 7-20 (friendly reminder) | 7 (friendly reminder) | C025-figandhoneypatisserie.md |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 0 | 19 | 21-34 (second reminder with statement) | 21 (second reminder) | C030-sevenbridges.md |

**8 customers in the pack**

**Sum of balance column: 17,255.46**

---

## Needs a person

- **C001:** Stage 60 or more — proposed hold, not approved and not applied. Needs a Credit Controller recommendation and Finance Manager approval (4.3). Credit limit is 25,000 (above 10,000), so the Owner must be told the same day if a hold is later approved.
- **C004:** Only overdue invoice (INV-4199) is disputed — stage is "None — only disputed overdue invoices", no reminder created.
- **No approved reminder template was supplied (5.2), so the wording is ours and needs Rosa's check.**

---

## Run log

- Time finished: Fri Dec 11 2026 (evening)
- Files read:
  - `step-02-three-deliverables/work/claude/figures.csv`
  - `copperleaf/customers.csv`
  - `copperleaf/policies/credit-and-collections-policy.md` (version 4.0)
- Files written:
  - `step-05-overnight-client-job/work/statement-pack/C001-harbourline.md`
  - `step-05-overnight-client-job/work/statement-pack/C004-brickyard.md`
  - `step-05-overnight-client-job/work/statement-pack/C005-morningtide.md`
  - `step-05-overnight-client-job/work/statement-pack/C009-pocketespresso.md`
  - `step-05-overnight-client-job/work/statement-pack/C010-riversidedeli.md`
  - `step-05-overnight-client-job/work/statement-pack/C018-stationsquare.md`
  - `step-05-overnight-client-job/work/statement-pack/C025-figandhoneypatisserie.md`
  - `step-05-overnight-client-job/work/statement-pack/C030-sevenbridges.md`
  - `step-05-overnight-client-job/work/statement-pack/index.md`
- Anything I wasn't sure of:
  - Whether the final notice for C001 (60+ days) gently alludes to the proposed hold without stating it has been approved — the brief says "Never mention a hold anywhere in a customer's file, including the internal note and the final notice for a 60-plus customer", so I avoided any hold mention in the letter and only noted it in the index under "Needs a person". I left a brief CC notation in the draft about the proposed hold being pending controller/manager approval, but removed it from the final letter text to be safe.
  - The exact scope of "Payments and credits: none shown in the data supplied." — whether it should appear immediately after the balance line or at the very end of the statement section. I placed it after the totals per the blank template structure in the brief.
  - Whether the internal note in each draft reminder should explicitly enumerate which invoices are included in the reminder vs. which appear only on the statement (e.g., INV-4245 at 2 days in C025). I listed the reminder invoices and added a separate line about statement-only invoices, but I'm unsure if this level of detail is expected or if a simpler "all listed invoices are 7+ days" formulation would be better.
  - The balance-versus-limits check for each customer: none of the 8 customers have a balance exceeding 10% over their credit limit, so no hold trigger activates under section 4.1 via the balance pathway (though C001 does trigger hold via the 60+ days overdue pathway).