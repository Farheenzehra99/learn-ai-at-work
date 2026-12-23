# Final 10 percent — evidence review of the reminder run

**Reviewed against:** `first-10.md` review contract (written before the run)  
**Evidence used:** `rhythm-run/reminder-list.md`, `rhythm-run/record.md`, `figures.csv`, policy §5.1  
**Reviewer:** learner (for Ben/Rosa) · **Date:** 2026-12-23  
**Order (3.4):** flags first → approval queue → spot-check by risk → the one number → correct at source → approve

---

## 1. Flags first (from record + list)

| Flag | Finding |
| --- | --- |
| No blocking stops | Correct — record says none |
| Day 45 empty | Expected; not a miss |
| INV-4161 day 60 | Recommend-only path used; **approval queue item** for Rosa (not auto-hold) |
| INV-4199 excluded | Correct by §6.2 |

No hidden warning left unread.

## 2. Approval queue

| Item | Decision |
| --- | --- |
| INV-4161 hold proposal (60) | **Hold for Rosa** — person-only (§4.3); not approved as auto-action |
| Day-45 rows | None this week |
| Customer sends | **None in queue** — list only; §5.3 still gates every message |

Queue clear of worker-executed sends: **yes**.

## 3. Spot-check by risk (policy 5.1 stages)

Independent recount from figures.csv (as-of 2026-11-02), stages 7/21/35/45/60, window 2–8 Nov:

| Check | Result |
| --- | --- |
| Row set matches recount | **Pass** — same 10 invoices |
| Stage per row | **Pass** — mark = due + §5.1 days |
| INV-4199 not on list | **Pass** |
| Paid/credited not on list | **Pass** (none in extract) |
| Authority rows (45/60) labeled person | **Pass** |
| No "already sent" wording | **Pass** |
| Open amounts match figures.csv | **Pass** on all 10 (spot: INV-4224 3,037.99; INV-4161 1,115.12; INV-4245 521.27) |

## 4. The one number

Listed open amount total = **12,428.42**  
Re-sum of the same 10 open_amount values = **12,428.42** → **matches**.

Stage counts 3+4+2+0+1 = **10** → matches row count.

## 5. Problems found and where each came from

| # | Problem | Came from | Fix in that place |
| --- | --- | --- | --- |
| 1 | One-line chat used wrong date/stages (see `one-line-run.md`) | **Brief / first 10 missing** (skipped) | Already fixed: `first-10.md` written **before** this run; standing reminder procedure keeps as-of + §5.1 table |
| 2 | None found in **this** run's output against review contract | — | — |
| 3 | Day-60 row could be misread as "already held" | Output wording risk | List already says propose/approve; keep that wording in standing instructions |

No output-only patch needed: the weak failure was fixed at **first 10**, not by editing numbers after the fact.

## 6. Approval

**Approved** as a **draft reminder list for Ben** (not for sending).  
Person sends remain outside this approval (§5.3). Day-60 hold still waits on Rosa.

**Signed:** learner, 2026-12-07 · for Copperleaf: Ben reads list; Rosa approves any hold.