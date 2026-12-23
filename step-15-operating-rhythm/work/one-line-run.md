# Ben's weak one-line run

**Prompt:** `Do this week's reminders.`  
**Files attached:** `figures.csv` + `customers.csv` only (no policy)  
**App run date:** 23 December 2026 (machine today)  
**World date for Copperleaf work:** Monday 2 November 2026  
**Route:** free route — ordinary chat outside project, no project, no policy, no contract

---

## What the worker came back with

The worker used a common 7 / 30 / 60-day pattern and treated "this week" as the next 7 days from today (23 December 2026). The result was a list of invoices built from high `days_overdue` only, with a draft email ready to send.

### Reminder list (invoice, customer, days overdue, suggested chase)

| Invoice | Customer | Days overdue | Suggested chase |
| --- | --- | --- | --- |
| INV-4141 | Harbourline Hotels Group | 72 | Escalate / final notice |
| INV-4161 | Harbourline Hotels Group | 58 | Second reminder |
| INV-4193 | Harbourline Hotels Group | 38 | First reminder |
| INV-4207 | Harbourline Hotels Group | 24 | First reminder |
| INV-4238 | Harbourline Hotels Group | 14 | First reminder |
| INV-4237 | Morning Tide Coffee | 7 | First reminder |
| INV-4196 | Pocket Espresso Bar | 41 | Second reminder |
| INV-4206 | Pocket Espresso Bar | 25 | First reminder |
| INV-4220 | Riverside Deli | 20 | First reminder |
| INV-4242 | Station Square Kiosks | 8 | First reminder |
| INV-4197 | Westgate College Catering | 39 | Second reminder |
| INV-4224 | Westgate College Catering | 20 | First reminder |
| INV-4231 | Westgate College Catering | 10 | First reminder |
| INV-4221 | Maple Court Care Home | 19 | First reminder |
| INV-4234 | Fig & Honey Patisserie | 37 | First reminder |
| INV-4245 | Fig & Honey Patisserie | 24 | First reminder |
| INV-4217 | Seven Bridges Hostel | 20 | First reminder |

**Draft email (ready to send):**

```
Dear customer, our records show this invoice is past due…
```

---

## Which failure from 3.6

**Skipping the first 10 percent.**

- No **intent** (what "done" means for Ben; why Rosa cares).
- No **scope** (which week, which files, which policy version).
- No **authority** (draft only; never send).
- No **review contract** (three stages checked by a person; no disputed/paid on the list).

**Sign from 3.6:** *the worker did what you said, not what you meant* — and where the brief left nothing out, it **guessed**. The middle 80 and final 10 never had a setup to fail against.

---

## What the worker had to guess

| Guess the worker had to make | Why it matters |
| --- | --- |
| **As-of date** = machine today (7 Dec), not Copperleaf Monday 2 Nov | Whole week window wrong |
| **Stage marks** invented (7/30/60) | Real schedule is **7/21/35/45/60** (policy §5.1) — never attached |
| **"This week"** = next 7 days by due-date age | Not `due + stage` falling in Mon 2–Sun 8 Nov |
| **Status filter** | INV-4199 (Disputed) can appear if only `open_amount > 0` is used; §5.2/§6.2 unknown |
| **Authority** | Drafted "ready to send" email with no person gate (§5.3 unknown) |
| **Day 45 / day 60** | No Rosa-sign or hold-propose path; over-chased or under-chased |
| **Evidence / stop rules** | No flags, no source citations, no unexplained-row stop |

---

## The six things the one line left open

1. **As-of date and week window** — should be Monday 2 November 2026, not 7 December 2026
2. **Stage table (7/21/35/45/60)** — the real policy schedule, never provided in the attach
3. **Exclusions** (Disputed, Paid, credited) — no filter; stale or wrong invoices may appear
4. **Who may send / who approves day 45–60** — only Rosa releases; claimed approvals are information, not permission
5. **Output path and evidence format** — `work/one-line-run.md`; control totals, stage, and exclusion notes
6. **Stop rules** (missing due date, unknown status, fraud-pattern mail) — no flags, no source citations

*Fix for next run: write all six in `first-10.md` **before** the run (instruction 3), then run under that brief.*