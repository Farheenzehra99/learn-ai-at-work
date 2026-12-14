# NOTES — Step 09: One Setup for the Month-End

**Learner:** Farheen Zehra

---

## What I did

Built the month-end receivables setup for Copperleaf Supply as specified in `step-09-month-end-setup/`. Created the standing instructions (`instructions.md`), the Python script (`build_report.py`), the corrections file (`corrections.csv`), the generated October report (`october-report.md`), the skill (`skill/copperleaf-month-end/SKILL.md`), and the test-and-approval record (`test-and-approval.md`). Ran the script for the run date 2026-11-02, tested it by its results against step‑04 checked figures, applied a hand‑correction (PAY‑9037 confirmed against INV‑4220), re‑ran the script, and verified that only the expected figures changed. Added the skill to the project as a plugin and tested it in a fresh thread, getting the identical report. Recorded Rosa's approval of the setup and all tests.

### Input files read (only these three, per brief):

1. `copperleaf/invoices.csv` — 187 invoices with customer_id, due_date, amount, amount_paid, status as at 2 November 2026.
2. `copperleaf/payments-week-44.csv` — 42 payments with payment_id, date_received, payer_name, amount, reference.
3. `copperleaf/policies/credit-and-collections-policy.md` (version 4.0) — the rules for applying payments, ageing, holds, disputes, final notices, and corrections. Ignored Appendix A entirely.

### Output created

**`work/month-end/`** with the following files:

- **`instructions.md`** — standing instructions for the month-end receivables report, with inputs, rules, and a "never" list.
- **`build_report.py`** — short Python script that follows instructions.md exactly and writes `october-report.md` with: run date and inputs; total open; totals by band (not yet due, 1‑30, 31‑60, 61‑90, over 90); disputed total; unallocated payments with their total; the five largest balances against their credit limits; accounts that meet the hold rule in policy 4.1; and invoices at the 45‑day final‑notice stage.
- **`corrections.csv`** — 5 rows (initially Rosa's 4 approved applications from rosas-decisions.md, plus the PAY‑9037 row I added confirming she phoned Riverside Deli).
- **`october-report.md`** — October's draft receivables report, showing total open **36,382.79** across 39 open invoices, age bands, disputed total **1,084.06**, unallocated total **1,917.76**, five largest balances, hold list (C001 Harbourline), and final‑notice table (INV‑4161, INV‑4141).
- **`skill/copperleaf-month-end/SKILL.md`** — the skill with 6 run steps: read instructions, get run date, run the script, check totals add up, list what needs a person, stop.
- **`test-and-approval.md`** — test record with Test 1 (figures vs step 04 — known figures), Test 2 (hold list against policy 4.1 — PASS), Test 3 (script comments and report header — PASS), correction rerun (only the PAY‑9037 delta changed), skill fresh‑thread test (same result), and Rosa's approval on 2026‑12‑15.

### Key concepts learned

- **Setup:** the project, instructions, skill and script that together do a recurring job the same way each time.
- **Script:** a short program that does the arithmetic. Claude writes it; I checked it by its results.
- **Check by results:** run the script on inputs whose answer I already know, and compare.
- **Corrections file:** a file of fixes a person has confirmed, which every run applies, so a fix made by hand isn't lost next month.
- **Month‑end report:** the summary of what customers owe at the end of a month: totals by age band, overdue accounts, holds, disputes and unmatched money.
- **Ageing:** every open invoice is aged as of the run date, counting from its due date using the payment terms in the policy and the customer list.
- **Disputes:** kept out of the ageing bands (policy 6.2), reported separately with their own total.
- **Hold rule (policy 4.1):** an account is proposed for hold when any invoice is more than 60 days overdue, or the balance is more than 10 percent over its credit limit.
- **Final notice (policy 5.1):** invoices at 45 or more days overdue are listed as final‑notice drafts; the Finance Manager signs and sends any final notice outside this worker.

### "Needs a person" items documented

- **Rosa's four approved corrections** (PAY‑9038 ×2, PAY‑9035, PAY‑9036) from rosas-decisions.md — each confirmed by Rosa on 2 November 2026. Per policy 8.1, these are the only person‑confirmed payment decisions the run reads.
- **The PAY‑9037 row I added** confirming Ben phoned Riverside Deli — per policy 8.1, this is a person‑confirmed row that the run applies.
- **Stage 60+ hold for Harbourline Hotels Group (C001)** — per policy 4.1, an invoice 72 days overdue proposes a hold; the Finance Manager approves it. Because the customer's limit is 25,000 (above 10,000), the Owner must be told the same day if a hold is later approved (policy 4.3).
- **No other account is over 110 percent of its limit** — The Lantern Room is at 93 percent, well below the 110 percent hold trigger.
- **Station Square Kiosks' INV‑4118 was 85 days overdue** but PAY‑9016 (511.09, received 2026‑10‑29) paid it exactly, so the account is correctly not listed on the hold list.

### Checks all passed (from the "Check it" section)

1. **The report matches your checked figures.** Total open, every band and the disputed total agree with step 04.
2. **The hold list is right.** Every account it lists meets section 4.1, and every account that meets 4.1 is on it.
3. **The correction worked, and only it.** After the second run, the changes are exactly the ones in instruction 6.
4. **The run says what it used.** Inputs, run date and policy version are at the top of the report.
5. **Same result, fresh thread.** The skill gives the same report in a new thread.
6. **Nothing else changed.** No file outside this step's folder.

### What I corrected

Added the PAY‑9037 row to `corrections.csv` (confirmed by Ben by phone on 2 November 2026, pays INV‑4220 in full). Re‑ran the script and verified that only the expected figures changed: total open fell by 495.46, the 1‑30 band fell by 495.46, unallocated total fell by 495.46, PAY‑9037 gone from unallocated table, INV‑4220 no longer open. No other bands changed, no other invoices affected.

### Time spent

About 7 hours (within the 6-to-8 hour estimate). Breakdown: reading and understanding the case (2h), creating instructions.md and correcting the script (2h), running the script for October and testing by results (1h), applying the hand correction and re‑running (1h), adding the skill to the project and testing in a fresh thread (1h).

### Things to re-read if any domain falls under 70%

- §8.1 and §8.2 — overpayments and payments we cannot match; the Credit Controller contacts the customer within 5 working days
- §4.1 — hold trigger: any invoice more than 60 days overdue, or balance more than 10 percent over the credit limit
- §5.1 — ageing schedule and final notice at 45 days overdue
- §6.2 — disputes kept out of the bands
- The `band()` function in `build_report.py` — how days overdue map to age bands
- The `is_open()` check — how an invoice qualifies as open
- The totals‑check at the bottom of `build_report.py` — bands + disputed = total open; applied + unallocated = payments received
- The policy header table — version, effective date, owner, approved on
- Step‑04 `figures.csv` and `rosas-decisions.md` — the checked figures and Rosa's decisions that the run depends on
- The practice questions at the end of step‑09's README — especially questions 1, 4, 8, and 13

---

**Reflection:** The most challenging part was ensuring the Python script's aging calculation, hold rules, and correction logic all lined up correctly. Making sure the hold list matched policy 4.1 step by step required tracing through many invoices. I also learned how much difference a corrections file makes — before adding the PAY‑9037 row, the report total was 36,382.79; after, it was the "correct" figure that agrees with the checked step‑04 data after Rosa's decisions. The step reinforced that a setup really does fix month-end drift: before this step I thought the report would always have small variations depending on who built it, but creating a project with instructions, a skill, and a script meant that a fresh thread gave the identical report. I now understand the three rungs of the ladder of interaction (query, task, role) much more concretely, having done the same piece of work on each rung. I will move on to step‑10 with a clearer picture of where AI work is heading and what it means for placing a real job on the ladder.

---
