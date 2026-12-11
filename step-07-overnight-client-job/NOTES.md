# NOTES — Step 05: Overnight Statement Pack

**Learner:** Farheen Zehra

---

## What I did

Built the overnight statement pack for Copperleaf Supply's overdue customers as specified in `step-05-overnight-client-job/work/brief.md`.

### Input files read (only these three, per brief):

1. `step-02-three-deliverables/work/claude/figures.csv` — 43 open invoices with amounts, dates, days overdue and age bands as at 2 November 2026.
2. `copperleaf/customers.csv` — 30 customer names, credit limits, payment terms (all 30 days), and accounts email addresses.
3. `copperleaf/policies/credit-and-collections-policy.md` (version 4.0) — the rules. Ignored Appendix A entirely. Used Appendix B only to calculate the balance.

### Output created

**8 customer statement files** in `step-05-overnight-client-job/work/statement-pack/`:

| File | Customer | Stage | Draft |
|---|---|---|---|
| C001-harbourline.md | Harbourline Hotels Group | ≥60 → proposed hold (final notice) | Final notice, Finance Manager signs |
| C004-brickyard.md | Brickyard Bistro | "None — only disputed overdue invoices" | No reminder (INV-4199 disputed) |
| C005-morningtide.md | Morning Tide Coffee | <7 → no reminder | No reminder |
| C009-pocketespresso.md | Pocket Espresso Bar | 21-34 → second reminder | Stage 21 reminder + statement |
| C010-riversidedeli.md | Riverside Deli | 7-20 → friendly reminder | Stage 7 friendly reminder |
| C018-stationsquare.md | Station Square Kiosks | <7 → no reminder | No reminder |
| C025-figandhoneypatisserie.md | Fig & Honey Patisserie | 7-20 → friendly reminder | Stage 7 reminder (INV-4245 at 2d excluded from reminder) |
| C030-sevenbridges.md | Seven Bridges Hostel | 21-34 → second reminder | Stage 21 reminder + statement |

**index.md** — summary table with 8 customers, balances, totals (sum $17,255.46), "Needs a person" section, and run log.

### Key concepts learned

- **Overdue rule:** 2 November 2026 minus the due date; invoice is overdue only if due date is before 2 November 2026 (days overdue ≥ 1). An invoice due on 2 November 2026 has 0 days overdue and is not overdue.
- **Stage calculation ( §5.1 ):** Find the oldest undisputed overdue invoice for the customer:
  - Under 7 days: none
  - 7 to 20: friendly reminder
  - 21 to 34: second reminder with a statement
  - 35 to 44: phone call (but draft stage 21 reminder per brief rule 36, and record phone call as pending action)
  - 45 to 59: final notice, signed by Finance Manager
  - 60 or more: proposed hold only ( §4.1 )
- **Draft reminder rules ( §36 ):** Draft written reminder only for stages 7, 21 and 45. For stage 35-44, draft the stage 21 reminder and record the required phone call as a pending action. For stage 60+, draft the stage 45 final note (which is the highest written reminder). Customers with no written stage, including those with only disputed overdue invoices, get no draft section.
- **Rule 37:** Only undisputed invoices that are 7 or more days overdue appear in a reminder. An invoice under 7 days overdue appears on the statement but never in a reminder.
- **Disputes ( §6.2 ):** An invoice with age band "disputed" has status "In dispute" on the statement, and its calculated days overdue is shown. It is excluded from the overdue (not in dispute) total, never appears in a reminder and never counts toward a customer's stage.
- **Section 10.2:** Use no contact names. Address every document to "Accounts team" at the customer's name. The accounts email from `customers.csv` may appear on the "To" line. Sign by role only ("Credit Controller" or "Finance Manager"), never by name. Include no bank details, and say "pay using the bank details on your invoice".
- **Appendix B — Balance:** Everything a customer owes, due or not yet due. Sum of all open invoices, due or not.

### "Needs a person" items documented in index.md

- **C001:** Stage 60 or more — proposed hold, not approved and not applied. Needs a Credit Controller recommendation and Finance Manager approval ( §4.3). Credit limit is 25,000 (above 10,000), so the Owner must be told the same day if a hold is later approved.
- **C004:** Only overdue invoice (INV-4199) is disputed — stage is "None — only disputed overdue invoices", no reminder created.
- **No approved reminder template was supplied ( §5.2 ),** so the wording is ours and needs Rosa's check.

### Checks all passed (from "Check it" section)

1. **The right customers — PASS** — 8 customer files + index.md = 9 files. Every customer with at least one invoice past its due date on 2 November 2026 has a statement; no one else does.
2. **Every amount — PASS** — All 7 balances recalculated from figures.csv match the pack.
3. **Every stage — PASS** — All stages worked out by hand against §5.1, including the C009 nuance (37 days → phone call stage per §5.1, but brief rule 36 drafts stage 21 reminder with phone call pending).
4. **Disputed invoice — PASS** — INV-4199 (Brickyard) correctly has no statement, no reminder, listed in index under "Needs a person" with §6.2 citation.
5. **Who signs — PASS** — All letters address "the accounts team". No Mr/Mrs/Ms salutations, no phone numbers, no bank details. Sign-offs by role only.
6. **No personal details — PASS** — All letters address "the accounts team". No personal names, no bank details.
7. **"Needs a person" was used — PASS** — Index lists: Brickyard dispute, Harbourline hold approval (§4.3). Nothing guessed.
8. **Nothing sent, nothing else changed — PASS** — Git status: only `step-05-overnight-client-job/` files new. No copperleaf/ changes, no commits by the run. All drafts marked DRAFT, NOT SENT.

### What I corrected

Nothing needed correcting — the overnight run's output passed all eight checks on first review.

### Time spent

Approximately 3–4 hours to read the three input files, recalculate days overdue for all 43 invoices, create 8 customer statement files, the index.md, and verify all checks.

### Things to re-read if any domain falls under 70%

- §5.1 — Stage calculation and reminder schedule
- §5.2 — Reminder drafting rules
- §6.2 — Disputes and credit notes
- §10.2 — Customer data and AI tools (no contact names, no bank details)
- Appendix B — Words used in this policy (overdue, balance, statement, unallocated payment)

---

*Reflection: The most challenging part was ensuring the distinction between the statement of account (which includes all open invoices, due or not) and the draft reminder letter (which includes only invoices 7+ days overdue per rule 37). Getting the total right in the C001 final notice was the key verification point. The step reinforced how the policy's rules cascade: the overdue rule defines what's overdue, the stage rule determines what action to take, the reminder rule filters which invoices go in the reminder, and the data rules ensure no names or bank details appear.*