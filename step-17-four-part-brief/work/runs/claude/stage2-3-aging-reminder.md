# Run — Claude stages 2–3 (after stage 1 accepted)

**As-of:** 2026-11-02

## Stage 2 — open invoices aged

**Source:** `figures.csv` · **Rows:** 40 (39 Open + 1 Disputed)  
**Open total:** **36,878.25**  
**Bands (from extract):** Not yet due / 1–30 / 31–60 / 61–90 / Over 90 / Disputed own line (INV-4199 **1,084.06** not in age bands).

### Check vs step 2 (learner)

- Total **36,878.25** ✓ (step-02 my-checks)  
- INV-4199 disputed separate ✓  
- Applied invoices (e.g. INV-4215) absent ✓  

**Stage 2: PASS**

## Stage 3 — reminders due this week (draft only)

**Window:** mark ∈ [2026-11-02, 2026-11-08] · **Stages:** §5.1 7/21/35/45/60  
**Rows:** **10** · **Listed total:** **12,428.42**  
**Stage counts:** 7→3, 21→4, 35→2, 45→0, 60→1 (INV-4161 recommend hold only)  
**Excluded:** INV-4199 Disputed · Paid n/a · **Nothing sent (§5.3)**

Full table = step-15 `reminder-list.md` pattern (same known answers).

### Check vs step 15 (learner)

- 10 rows ✓ · 12,428.42 ✓ · no disputed ✓ · day 60 person-only ✓  

**Stage 3: PASS** · Run stopped for final 10 (person review).