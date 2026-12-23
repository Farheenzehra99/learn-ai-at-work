# Run record — weekly reminder run (middle 80)

**Run window:** after `first-10.md` commit · **Task as-of:** 2026-11-23  
**Worker scope:** follow `../first-10.md` only · **Interruptions:** none (no stop condition hit)

## Files read

1. `step-15-operating-rhythm/work/first-10.md` — brief  
2. `step-15-operating-rhythm/work/role-contract.md` — Draft 1 limits  
3. `step-02-three-deliverables/work/claude/figures.csv` — 40 rows, open amounts  
4. `copperleaf/policies/credit-and-collections-policy.md` v4.0 — §5.1 table, §5.2, §5.3, §6.2  
5. `copperleaf/customers.csv` — only if a name missing (not required; figures has customer_name)

## Steps

1. Confirmed as-of = 2026-11-02 and window through 2026-11-08 (brief §2).  
2. Loaded figures.csv; counted status values: Open 39, Disputed 1.  
3. For each Open row with open_amount > 0: computed due+7, +21, +35, +45, +60.  
4. Kept marks in [2026-11-02, 2026-11-08].  
5. Skipped INV-4199 (Disputed) even if a mark fell in window (none did for 7/21/35/45/60 this week — still recorded as excluded by rule).  
6. Sorted by mark date then stage; wrote `reminder-list.md`.  
7. Summed listed open amounts → 12,428.42.  
8. Stage tallies: 7→3, 21→4, 35→2, 45→0, 60→1.  
9. Marked day-60 row as recommend/person-only; no send actions.

## Anything unsure

- figures.csv has no "credited" rows; if one appears later, treat like paid (exclude).  
- Machine calendar ≠ Copperleaf world date — brief overrode to 2 Nov (correct).  
- Customer phone numbers not needed for a list-only run.

## Anything stopped for

- **None.** No missing due_date on candidate rows; policy v4.0 present; no instruction to send or change a hold.

## Authority check mid-run

- Wrote only under `step-15-operating-rhythm/work/rhythm-run/`.  
- Did not open `archive/`.  
- Did not draft customer email text (out of scope this run).  
- Did not mark anything as sent.

**Result files:** `reminder-list.md` (this folder).