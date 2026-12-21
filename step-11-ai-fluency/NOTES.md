## Three jobs

| Job | My answer | Right? |
|---|---|---|
| 1. "Turn this list of payments into a table sorted by amount." | automation | Yes |
| 2. "Help me work out why Harbourline's balance doesn't match their statement." We go back and forth. | augmentation | Yes |
| 3. "Every Monday morning, make the list of payment reminders due this week and leave it for Ben." Nobody watches it run. | agency | Yes |

---

## Plan-vs-run review (step 11)

**What I reviewed:** `work/plan-vs-run.md` — compared the 4D plan against the actual AI run for the payment reminder list, following the format from step 05.

**Kept? column:** All 12 rows marked **yes** — every plan line was kept, no plan items were discarded.

**What I'd change (summary of 12 rows):**
- Row 1: Add note that AI draft is not sent until Rosa signs (§11)
- Row 2: Record Ben's check date and initials at bottom of list file
- Row 3: Also show `amount_paid` or status column from figures.csv
- Row 4: Add "Missing data" section flagging unmatched figures.csv amounts
- Row 5: Keep — correctly follows policy §6.2 on disputed invoices
- Row 6: Record Ben's response/decision on disputed invoice in check log
- Row 7: Record Ben's check date and initials (as step 05 D4 requires)
- Row 8: Add verification step cross-checking each invoice against `invoices.csv`
- Row 9: Keep — already correctly scoped to approved files only
- Row 10: Keep — disclosure note reinforces this
- Row 11: Record date Ben was informed + his acknowledgment in check log
- Row 12: After Rosa signs, record **date + initials** at bottom of list file (step 05 D4 — Signs)

**Three stage checks (against policy §5.1 + figures.csv):**
| Invoice | Calculation | §5.1 stage | Match? |
| --- | --- | --- | --- |
| INV-4238 | due 2026-10-28 → +7 = 2026-11-04 (in week); days overdue Mon = 5 | **7** Friendly reminder (CC) | **yes** |
| INV-4217 | due 2026-10-14 → +21 = 2026-11-04; days overdue = 19 | **21** Second reminder + statement (CC) | **yes** |
| INV-4161 | due 2026-09-05 → +60 = 2026-11-04; days overdue = 58 (mark hits this week) | **60** Hold — CC proposes, **FM approves** | **yes** |

**Disputed check:** INV-4199 has status **Disputed** in figures.csv → **not** on the reminder list (§5.2 / §6.2). **Confirmed absent.**

**No day-45 this week:** no invoice has due_date + 45 in 2–8 Nov 2026.

**Files used:** `step-11-ai-fluency/work/plan-vs-run.md`, `step-11-ai-fluency/work/reminder-list.md`, `copperleaf/figures.csv` (from step 02), `copperleaf/policies/credit-and-collections-policy.md` (section 5 reminder schedule, section 6.2 disputes), `copperleaf/invoices.csv`

**Route:** core  
**Hours:** 3 in class, 2 at home, 5 total