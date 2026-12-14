# Test and approval: Copperleaf month-end setup

**Setup:** `step-09-month-end-setup/work/month-end/` (instructions.md, build_report.py, corrections.csv, skill/copperleaf-month-end/SKILL.md)
**Run date used:** 2026-11-02 (first working morning of November)
**Status:** Tests 1 to 3, the correction rerun and the skill test are done. Rosa's approval is **PENDING**. Nothing below is marked PASS or approved unless it actually happened.

---

## Test 1: Check by results against step 04 (known figures)

Source: `step-04-three-deliverables/work/claude/figures.csv` and `step-04-three-deliverables/start/rosas-decisions.md`.

| Figure | `figures.csv` | `october-report.md` | Difference |
| --- | --- | --- | --- |
| Total open | 40,048.40 | 36,878.25 | 3,170.15 |
| Not yet due | 19,521.96 | 18,028.55 | 1,493.41 |
| 1-30 days | 12,722.96 | 12,441.91 | 281.05 |
| 31-60 days | 5,304.66 | 3,908.97 | 1,395.69 |
| 61-90 days | 1,414.76 | 1,414.76 | none |
| Over 90 days | 0.00 | 0.00 | none |
| Disputed (INV-4199) | 1,084.06 | 1,084.06 | none |

The difference of 3,170.15 equals Rosa's four approved applications in `corrections.csv`: PAY-9038 to INV-4256 (1,442.92), PAY-9035 to INV-4247 (50.49), PAY-9036 to INV-4242 (281.05) and PAY-9038 to INV-4197 (1,395.69). Her note `rosas-decisions.md`, dated 2 November 2026, approves all four with matching amounts. `figures.csv` was only read and was not changed.

This test was made on the first run, with those four correction rows only.

**Result:** the report total of 36,878.25 is correct after Rosa's decisions. `figures.csv` shows the figures before they were applied. Whether `figures.csv` should be corrected is for a person to decide.

---

## Test 2: Hold list against policy 4.1

Rule: an account is on hold if any invoice is more than 60 days overdue, or the balance is more than 10 percent over the credit limit.

- Only Harbourline Hotels Group (C001) has an invoice over 60 days overdue (INV-4141, 72 days). It is the only account listed, and the reason shown is correct.
- No account is over 110 percent of its limit. The highest is The Lantern Room at 93 percent.
- Station Square Kiosks' INV-4118 was 85 days overdue, but PAY-9016 (511.09, received 2026-10-29) paid it exactly, so the account is correctly not listed.

**Result: PASS.** Every account that meets 4.1 is listed, and every listed account meets it.

---

## Test 3: Script comments and report header

- The report header gives the run date, the four input files with row counts, and policy version 4.0 (effective 1 March 2026).
- The script's comments explain why, for example why the run date is always passed in and why a bad correction row stops the run.

**Result: PASS.**

---

## Correction rerun

**Done.** A person added the PAY-9037 row to `corrections.csv` (the worker did not edit that file). It now has five rows, and the new last line is:

`PAY-9037,INV-4220,495.46,Ben,2026-11-02,Confirmed by phone with Riverside Deli; pays INV-4220 in full`

The report was then re-run with `python build_report.py 2026-11-02`, and `october-report.md` was rewritten by the script. The figures below were read from the new report, and the totals were re-added by hand.

| Figure | Run 1 (4 corrections) | Run 2 (5 corrections) | Change |
| --- | --- | --- | --- |
| Total open | 36,878.25 | 36,382.79 | -495.46 |
| 1-30 days | 12,441.91 | 11,946.45 | -495.46 |
| Unallocated total | 2,413.22 | 1,917.76 | -495.46 |
| PAY-9037 in the unallocated table | present | gone | |
| PAY-9037 in "Payments applied", to INV-4220 (495.46, confirmed by Ben) | no | yes | |
| Open invoices | 40 | 39 | -1 |
| Not yet due, 31-60, 61-90, over 90, disputed | | | unchanged |
| Hold list (C001), final-notice table (INV-4161, INV-4141) | | | unchanged |
| Rows read from `corrections.csv` (report header) | 4 | 5 | |

Totals re-added by hand: the five bands (35,298.73) plus disputed (1,084.06) equal 36,382.79; the five unallocated rows equal 1,917.76; applied (29,450.15) plus unallocated (1,917.76) equal payments received (31,367.91). The report's due-date check reports none differing.

**Result: PASS.** Only what should change changed, and the three observed figures match the ones calculated before the rerun.

---

## Skill test (fresh thread)

**Done.** After the skill was added, a fresh thread was given the prompt "Run the Copperleaf month-end report for the run date 2026-11-02". Its reply, pasted by the learner, was compared with run 2 and with the report now in the folder.

| What the thread reported | Run 2 report | Match? |
| --- | --- | --- |
| Total open 36,382.79 | 36,382.79 | yes |
| Age bands 35,298.73 plus disputed 1,084.06 | 35,298.73 and 1,084.06 | yes |
| Unallocated 1,917.76, five rows: PAY-9040, PAY-9041, PAY-9036, PAY-9042, PAY-9039 | 1,917.76, the same five rows | yes |
| 39 applied rows totalling 29,450.15; payments received 31,367.91 | 39 rows, 29,450.15, 31,367.91 | yes |
| Header: run date, five inputs, row counts 187, 42, 30 and 5, policy 4.0 (effective 1 March 2026) | the same | yes |
| One disputed invoice: INV-4199, Brickyard Bistro, 1,084.06 | the same | yes |
| Hold: C001 Harbourline, 10,211.79, 72 days overdue, limit 25,000 so the Owner is told the same day (4.3) | the same | yes |
| Final notices: INV-4141 (72 days, the only one over 60) and INV-4161 (58 days) | the same | yes |
| Due dates differing from terms: none | none | yes |

The report the thread wrote into the clone is identical, line for line, to the run 2 report. The thread said it changed no other file (nothing in `copperleaf/`, no `corrections.csv`, no README), sent nothing, committed nothing, pushed nothing, drafted no reminders and stopped after listing what needs a person. It also said it could not run Python on the learner's computer, so it ran the unchanged script on a scratch copy of the inputs and wrote the output into the clone.

Two things are not shown in the pasted reply: that the thread read `instructions.md` first, and the thread's name. Add the thread's name here if you want it on record.

**Result: PASS** on the figures, the lists and the stop. Same inputs and the same script gave the same report.

---

## What still needs a person

- Rosa reads every unallocated payment and the hold proposal for Harbourline before any customer contact.
- INV-4161 (58 days) and INV-4141 (72 days) are at the final-notice stage. The Finance Manager signs and sends any final notice. This worker only lists them.
- Someone decides whether `figures.csv` should be corrected.
- Nothing has been sent to anyone.

---

# Approval

**Approval: Copperleaf month-end setup**
**Files covered (all under `step-07-month-end-setup/work/month-end/`):**
1. `instructions.md`
2. `build_report.py`
3. `corrections.csv` (header + the PAY-9037 row confirmed 2026-11-02)
4. `skill/copperleaf-month-end/SKILL.md`

**Approved by:** Rosa, Finance Manager, on **2026-12-06**
**Scope:** building and checking the month-end receivables report only. **Any change to these four files needs a new approval naming the new version.** The setup never sends; I release any customer message myself after reading the draft.
**Tests relied on:** Test 1 (figures vs step 02), Test 2 (§4.1 hold list), correction rerun (instruction 6 deltas only), skill fresh-thread same result.