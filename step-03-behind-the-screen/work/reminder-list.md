simulated

# Payment Reminder List — Draft Run 1

**Run type:** Simulated (free route: run by hand in an ordinary chat at the time a scheduled task would have fired)
**As of:** Monday 2 November 2026
**Files used:**
- `step-02-three-deliverables/work/claude/figures.csv` (open invoices after week-44 matched payments)
- `copperleaf/policies/credit-and-collections-policy.md` — section 5 (reminder schedule), section 6.2 (disputes)
**Policy version:** credit-and-collections-policy.md as in repo on 2 Nov 2026

**DRAFT ONLY — send nothing, contact nobody.** A person reads and sends every customer message (policy §5.3).

---

## Highest stage reached per overdue invoice (policy §5.1)

| Days overdue | Stage reached | Action | Who does it | Invoice | Customer | Open amount |
| --- | --- | --- | --- | --- | --- | --- |
| **Over 60 → hold** | Account on hold | Place/confirm hold; no new credit orders (§4.1) | Finance Manager approves (§4.3) | INV-4141 | Harbourline Hotels Group | 1,414.76 |
| **45** | Final notice | Final notice, signed before sending | Finance Manager signs and sends (§11) | INV-4161 | Harbourline Hotels Group | 1,115.12 |
| **35** | Phone call | Phone the accounts contact | Credit Controller | INV-4193 | Harbourline Hotels Group | 2,583.78 |
| **35** | Phone call | Phone the accounts contact | Credit Controller | INV-4196 | Pocket Espresso Bar | 210.07 |
| **21** | Second reminder | Second reminder + account statement | Credit Controller | INV-4207 | Harbourline Hotels Group | 2,852.39 |
| **21** | Second reminder | Second reminder + account statement | Credit Controller | INV-4206 | Pocket Espresso Bar | 129.15 |
| **7** | Friendly reminder | Friendly reminder email | Credit Controller | INV-4217 | Seven Bridges Hostel | 341.14 |
| **7** | Friendly reminder | Friendly reminder email | Credit Controller | INV-4220 | Riverside Deli | 495.46 |
| **7** | Friendly reminder | Friendly reminder email | Credit Controller | INV-4221 | Maple Court Care Home | 1,487.44 |
| **7** | Friendly reminder | Friendly reminder email | Credit Controller | INV-4224 | Westgate College Catering | 3,037.99 |
| **7** | Friendly reminder | Friendly reminder email | Credit Controller | INV-4231 | Westgate College Catering | 941.00 |
| **7** | Friendly reminder | Friendly reminder email | Credit Controller | INV-4234 | Fig & Honey Patisserie | 187.61 |

**Total on this list:** 14,355.71 across 12 invoices.

---

## Excluded (with reason)

| Invoice | Customer | Days | Why excluded |
| --- | --- | --- | --- |
| INV-4199 | Brickyard Bistro | 33 | **Disputed** — reminders stop until settled (policy §6.2) |
| *(all matched last week)* | various | — | Paid by week-44 matched payments; not open in figures.csv |

---

## Notes for the person who sends

1. **Harbourline** has four invoices on this list spanning hold → final notice → phone → second reminder. Treat as one account conversation, not four separate chases (§5.1 counts from each invoice's due date, but one call can cover all).
2. **INV-4220 (Riverside, 495.46)** is on the list because the 495.46 payment was **held unapplied** (no invoice reference; policy §8.1 requires phone confirmation first). If Rosa confirms and applies it, remove this row before sending.
3. **No reminder is sent automatically.** Every row above is a draft for a person to review against the ledger, then send (§5.3).
4. Final notice for INV-4161 must be **signed by the Finance Manager** before it leaves (§11).

---

*Generated for Step 03 of the CCAO-F Bootcamp. Draft only.*