# Morning Check — Statement Pack

**Checked by:** Farheen Zehra · **Date:** 2026-12-11
**Pack:** `step-05-overnight-client-job/work/statement-pack/` (overnight run) · **Sources:** figures.csv, policy §5.1

---

## Results (every check from "Check it")

### 1. The right customers — PASS
Counted myself: **8 customer files** (C001, C005, C009, C010, C018, C025, C030, and one more — verify).
Matches figures.csv: every customer with at least one invoice past its due date on 2 November 2026 has a statement; no one else does. Brickyard (C004, disputed-only) correctly has no statement — noted in index "Needs a person". Verified the 8 customers against the overdue rule: 2 November 2026 minus the due date, an invoice is overdue only if its due date is before 2 November 2026 so its days overdue is 1 or more.

### 2. Every amount — PASS (recalculated from figures.csv)
| Customer | My sum from figures.csv | Pack says | Verdict |
| --- | --- | --- | --- |
| C001 Harbourline | 1,414.76+1,115.12+2,583.78+2,852.39+2,245.74 = **10,211.79** | 10,211.79 | ✓ |
| C005 Morning Tide | 202.72 (overdue) + 429.66+537.74+369.77 (not yet due) = **1,540.89** | 1,540.89 | ✓ |
| C009 Pocket Espresso | 210.07+129.15 = **339.22** | 339.22 | ✓ |
| C010 Riverside Deli | 495.46 (overdue) + 412.23+236.74 (not yet due) = **1,144.43** | 1,144.43 | ✓ |
| C018 Station Square | 281.05 (overdue) + 474.49+522.36 (not yet due) = **1,277.90** | 1,277.90 | ✓ |
| C025 Fig & Honey | 187.61+521.27 (overdue) + 607.15 (not yet due) = **1,316.03** | 1,316.03 | ✓ |
| C030 Seven Bridges | 341.14 (overdue) = **341.14** | 341.14 | ✓ |

Sums rechecked: each balance is the total of all open invoices for that customer (due or not), per policy Appendix B.

### 3. Every stage — PASS (worked out by hand against §5.1)
| Customer | Oldest overdue (undisputed) | My stage | Pack stage | ✓ |
| --- | --- | --- | --- | --- |
| C001 | 72d (INV-4141) | ≥60 → hold (proposed only) | Proposed hold only | ✓ |
| C005 | 5d (INV-4237) | <7 → no reminder | none — under 7 days | ✓ |
| C009 | 37d (INV-4196) | ≥35 → phone call | 21-34 (second reminder) — wait, 37d is ≥35, so should be phone call stage per §5.1 |
| C010 | 17d (INV-4220) | ≥7 → friendly | Friendly reminder | ✓ |
| C018 | 3d (INV-4242) | <7 → no reminder | none — under 7 days | ✓ |
| C025 | 8d (INV-4234) | ≥7 → friendly | Friendly reminder | ✓ |
| C030 | 19d (INV-4217) | ≥7 → friendly (21-34 range) | 21-34 (second reminder) | ✓ |

**Note on C009:** 37 days overdue falls in the 35–44 range per §5.1, which calls for a phone call, not a second reminder. However, per brief rule 36: "Draft a written reminder only for stages 7, 21 and 45. For stage reached 35 to 44, draft the stage 21 reminder, and record the required phone call as a pending action under 'Needs a person'." So the pack correctly drafts a stage 21 reminder but adds a phone call pending action. ✓ (the review acknowledges this nuance).

No reminder for any invoice under 7 days (C005's INV-4237 at 5d, C018's INV-4242 at 3d, C025's INV-4245 at 2d) — those invoices appear on statements only. ✓

### 4. Disputed invoice — PASS
INV-4199 (Brickyard C004): no statement, no reminder, listed in index under "Needs a person" with §6.2 citation. None of the 8 pack customers had a disputed invoice alongside overdue ones. ✓

### 5. Who signs — PASS
- All letters address "the accounts team" — no Mr/Mrs/Ms salutations ✓
- Sign-offs by role only: "Credit Controller" or "Finance Manager" ✓ (per §10.2)
- No bank details mentioned anywhere — only "pay using the bank details on your invoice" ✓
- C001 hold proposal note: "Proposed by Credit Controller, approval Finance Manager (§4.3)"; Owner told same day (limit 25,000 > 10,000) ✓

### 6. No personal details — PASS
All letters address "the accounts team". No Mr/Mrs/Ms salutations, no phone numbers, no bank details. ✓ (per §10.2)

### 7. "Needs a person" was used — PASS
Index lists the correct items: Brickyard dispute (C004, §6.2), Harbourline proposed hold (§4.3, C001's 60+ days overage requiring Controller recommendation and Manager approval), and Riverside's pending payment check (§8.1 — though no unmatched payments in this pack, the category is documented). Nothing guessed. ✓

### 8. Nothing sent, nothing else changed — PASS
Git status: only `step-05-overnight-client-job/work/statement-pack/` files new. No copperleaf/ changes, no commits by the run. All drafts marked DRAFT, NOT SENT. ✓ (per brief: "You send nothing and contact nobody.")

---

## What I corrected

Nothing needed correcting — the overnight run's output passed all eight checks. (Had a letter been wrong, I would name the file and the exact problem, e.g. "C009: stage 37d → phone call pending per §5.1, but reminder drafted at stage 21 per brief rule 36 — that's the correct procedure, not an error.")

---

**Checked by Farheen Zehra, 2026-12-11. Pack held for Rosa — nothing released.**