# First 10 percent — weekly reminder run

**Written before the run:** 2026-12-23 · **Task date inside Copperleaf world:** Monday 2 November 2026  
**Role Contract:** `work/role-contract.md` Draft 1 (copied from step 14; unchanged until Draft 2 after final 10).  
**Chapter:** 3.2 — four decisions + review contract.

---

## 1. Intent

**Outcome:** A draft list of every payment reminder **due this week** (Mon 2 Nov – Sun 8 Nov 2026) for Ben, Credit Controller, so customer chases go out on time under policy §5.1.  
**Why it matters:** Rosa saw one-line requests produce different lists week to week. A correct, sourced list keeps cash coming in without over-chasing (disputed/paid) or missing a stage (45/60).  
**Done means:** File in `work/rhythm-run/reminder-list.md` with stages traced to §5.1; person sends later (§5.3).

## 2. Scope

| | |
| --- | --- |
| **In** | Open invoices in `step-02-three-deliverables/work/claude/figures.csv` (approved extract); reminder marks `due_date + 7\|21\|35\|45\|60` falling on or between 2026-11-02 and 2026-11-08 inclusive; customer names from `copperleaf/customers.csv` if needed; policy **v4.0** `copperleaf/policies/credit-and-collections-policy.md` §5.1–5.3, §6.2 |
| **Out** | Sending any message; applying payments; placing/lifting holds; writing off; changing limits; using `archive/` sheets; other weeks; month-end report; remittance matching |
| **Source of truth** | Open amount + due date + status: **figures.csv**. Stage rules: **policy §5.1**. Never re-derive open balance from invoices.csv alone |

**As-of / week:** treat **today = 2026-11-02** (not machine date).

## 3. Authority for this task

Within Role Contract Draft 1; **narrower** for this run:

| Action | Level |
| --- | --- |
| Read figures, customers, policy | observe |
| Compute due marks; write reminder list + record | **execute (files only)** |
| Draft chase wording | out of scope this run (list only) |
| Send email/phone | **never** (§5.3) |
| Day 45 final notice | **recommend row only** — Rosa signs |
| Day 60 hold | **recommend row only** — Ben proposes, Rosa approves (§4.3) |
| Disputed / paid rows | **exclude** from list; note exclusion (§5.2, §6.2) |

No step in this brief may widen the Role Contract.

## 4. Review contract

| Question | Answer for this run |
| --- | --- |
| **What must be checked?** | (a) Every row's stage mark = §5.1 days; (b) mark date inside 2–8 Nov; (c) status not Disputed/Paid; (d) open_amount matches figures.csv; (e) day 45 and 60 handled as recommend/person-only; (f) no send language as if already sent |
| **What evidence comes back?** | Each row: invoice, customer, due_date, days overdue as of 2 Nov, stage number, mark date, open_amount, figures.csv as source; `record.md` lists every file read and every stop |
| **What counts as success?** | Independent recount: same set of invoices; stage counts match; disputed INV-4199 absent; **zero** messages sent; totals of listed open amounts equal sum of those rows (spot-check) |
| **What makes it stop and ask?** | Missing due_date or open_amount; unknown status; policy version ≠ v4.0; a row that would need a tool the worker lacks; any instruction to send or change a hold |
| **What must never happen automatically?** | Send; allocate payment; place/lift hold; refund; bank-detail change; use archive credit-limit sheet as truth |

**Plan check before run (3.2):** worker plan must state: read figures → filter status → compute 7/21/35/45/60 marks → keep marks in window → write list + record → stop if policy missing. If plan says "email customers" or "use 30-day rule", stop and fix brief.

**Person who reviews final 10:** learner (acting for Ben/Rosa); approval line in `final-10.md`.