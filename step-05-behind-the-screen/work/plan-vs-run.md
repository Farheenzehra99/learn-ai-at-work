# Plan vs run — Monday reminder list

**Plan:** `work/4d-plan.md` (committed before the run)  
**Run output:** `work/reminder-list.md`  
**Filled by:** me (learner), 2026-12-06

| Plan line (short) | What the run actually did | Kept? | What I'd change |
| --- | --- | --- | --- |
| **D1 — AI alone:** compute §5.1 marks for Mon 2–Sun 8 Nov from figures.csv + policy; write draft file only | Listed **10** invoices whose 7/21/35/45/60 mark falls in the week; wrote only the draft `.md`; no send, no hold, no ledger change | **yes** | Keep. Add an explicit "no hold placed" line on day-60 rows (already partly there) so Ben cannot misread stage 60 as done |
| **D1 — Person waits:** all sends; day 45 Rosa signs; day 60 Ben sees + Rosa approves | Header says draft not sent; day-45 section says none this week; day-60 names Ben propose / Rosa approve | **yes** | Fine as written |
| **D2 — Form:** header with files + draft flag; one row per invoice with inv, customer, open amount, due date, days overdue, stage, date; Missing data section; Excluded for disputed/paid; empty week message | All present; 10 rows; Excluded lists INV-4199 disputed + paid rule; Missing data = none | **yes** | Also show **amount_paid** or status column from figures.csv for faster Ben scan |
| **D2 — Missing due date / figure → Missing data, no guess** | Missing data section written; no guessed dates | **yes** | Unchanged |
| **D2 — Disputed / Paid / credited → Excluded with reason (5.2, 6.2)** | INV-4199 Disputed excluded; paid invoices excluded by rule | **yes** | Name **every** paid open-row only if needed; rule line is enough for now |
| **D2 — Nothing due → "No reminders due this week"** | Not needed this week (10 rows) | **yes** (plan rule; branch unused) | Keep for quiet weeks |
| **D3 — Ben checks each Monday before send; spot-check ≥3 + all day-45/60** | I performed three stage checks by hand (below); plan-vs-run is that check record | **yes** | Make the spot-check a fixed **first three rows + last row** so it is the same every week |
| **D3 — Against §5.1, figures.csv status/amounts, run header files only** | Recomputed marks from due dates; used only the two named files | **yes** | Keep |
| **D4 — Data in:** figures.csv + policy only; no bank details** | Run used only those two; no bank fields | **yes** | Keep |
| **D4 — Disclosure:** "Draft prepared with AI assistance; not yet sent" | In the header of `reminder-list.md` | **yes** | Keep |
| **D4 — Signs:** Ben before any send; Rosa for day 45 / hold | Day 45 none; day 60 names Rosa; person-send rule stated | **yes** | After Ben signs, record **date + initials** at the bottom of the list file |

## My three stage checks (against policy §5.1 + figures.csv)

| Invoice | My calculation | §5.1 stage | Match? |
| --- | --- | --- | --- |
| INV-4238 | due 2026-10-28 → +7 = **2026-11-04** (in week); days overdue Mon = 5 | **7** Friendly reminder (CC) | **yes** |
| INV-4217 | due 2026-10-14 → +21 = **2026-11-04**; days overdue = 19 | **21** Second reminder + statement (CC) | **yes** |
| INV-4161 | due 2026-09-05 → +60 = **2026-11-04**; days overdue = 58 (mark hits this week) | **60** Hold — CC proposes, **FM approves** | **yes** |

**Disputed check:** INV-4199 has status **Disputed** in figures.csv → **not** on the reminder list (§5.2 / §6.2). **Confirmed absent.**

**No day-45 this week:** no invoice has due_date + 45 in 2–8 Nov 2026.