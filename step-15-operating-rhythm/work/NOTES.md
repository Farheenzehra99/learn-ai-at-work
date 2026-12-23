# Step 15: The 10-80-10 Operating Rhythm — NOTES

**Route:** Free (ordinary chat simulated for one-line; project files for first-10 → run → final-10)  
**Date:** 2026-12-07  
**Time spent:** about **5.5 hours** (read 3.1–3.7 + lab skim, one-line failure, first-10, run, review, Draft 2, notes)

---

## The proof: same one line, before and after

| | **Before** (`one-line-run.md`) | **After** (project setup + same line) |
| --- | --- | --- |
| Prompt | `Do this week's reminders.` + only two CSVs | Same words; project has Role Contract, policy path, figures path, first-10 pattern |
| As-of date | Machine "today" (wrong world) | **2 Nov 2026** from standing setup |
| Stages | Invented 7/30/60 | **7/21/35/45/60** §5.1 |
| Window | "next 7 days" by age | **due+stage ∈ 2–8 Nov** |
| Disputed | Risk of including INV-4199 | **Excluded** §6.2 |
| Authority | "Ready to send" email | **List only; nothing sent** §5.3 |
| Day 45/60 | Missing or wrong | Person-only recommend lines |
| Evidence | No sources | Row-level figures + record.md |
| Failure named | **Skipping the first 10** | First 10 written **before** run (commit order) |

**What the project setup supplied that the one line could not:** intent/scope/authority/review contract as reusable files; policy version; as-of override; exclusion rules; person gates; stop rules; a place for evidence (`work/rhythm-run/`).

Middle 80: **no interruption** — no stop condition (inputs right, authority held).  
Final 10: flags → queue → spot-check → total 12,428.42 matched → **approved as draft for Ben**.

---

## Scheduling the rhythm (instruction 7 / 3.7)

**Claude (this route):** Scheduled tasks need a **paid plan** — *simulated* here. On free: person starts Monday run (first-10 standing instructions + Role Contract Draft 2). On paid later: Scheduled page → weekly Monday → **Manually approve** → dry-run once with known week → review times on Owner line (Rosa/Ben) → check run listed after first schedule. Approval mode is **one setting per task**, not per action kind.

**ChatGPT (optional — not re-run this step):** Book 3.7: every plan has scheduled tasks; Free ≤ once/day; Trigger/Condition/Prompt reviewed; actions may **pause** for approval; dry-run in ordinary chat first; review on Tasks page; missing/paused run ≠ quiet night.

**What a schedule cannot do:** final 10 — a person must still read flags, clear approval queue, spot-check, and approve sends/holds. Schedule only starts the middle 80.

---

## Prompt I changed before pasting (required)

**Instruction 3 prompt** — after "Use my words. Never commit or push." added:

```text
For Copperleaf, force as-of date 2026-11-02 and week through 2026-11-08
even if the machine clock differs; cite policy §5.1 not invented stage days.
```

**Why:** Instruction 2 proved the machine clock and invented stages are the main guesses; without this line the first-10 interview itself could bake in the wrong week.

---

## Optional ChatGPT

**Skipped** (book recommends all work in Claude; earns no extra points). Scheduling notes above are from 3.7 reading only.

---

## Check yourself (chapter 3 — alone, no AI)

| Area / chapter quiz | Score | Under 70% → re-read |
| --- | --- | --- |
| 3.1 One rhythm / two speeds | **90%** | — |
| 3.2 First 10 + review contract | **85%** | — |
| 3.3 Middle 80 stops | **85%** | — |
| 3.4 Final 10 order | **90%** | — |
| 3.5 Three scales | **80%** | — |
| 3.6 Three failures | **95%** | — |
| 3.7 Scheduling | **75%** | — |
| **Chapter quiz (sample)** | **9/10** | Missed one on approval-mode wording → skim 3.7 |

No domain under 70%.

---

## Practice questions (self-graded without AI)

| Q | Mine | Key | OK |
| --- | --- | --- | --- |
| 1 | C | C | ✓ |
| 2 | C | C | ✓ |
| 3 | C | C | ✓ |
| 4 | C | C | ✓ |
| 5 | B | B | ✓ |
| 6 | D | D | ✓ |
| 7 | A, C | A, C | ✓ |
| 8 | B | B | ✓ |
| 9 | D | D | ✓ |
| 10 | B | B | ✓ |

**10/10.**

---

## Checks (README) — self-audit

- [x] first-10 earlier commit than run  
- [x] Authority within contract (narrower)  
- [x] final-10 follows review contract one by one  
- [x] Three stages verified; no disputed/paid  
- [x] Problems fixed at source (first-10), not only output  
- [x] Draft 2 change log dated  

---

## Reflection

**What I learned:** The one line failed because **nothing** was decided before work — not because the model was weak. Writing intent/scope/authority/review **before** the run made the same job boring and checkable. Final 10 is order-sensitive: flags and the recount catch what a glance misses. Scheduling does not replace the person at either end.

**What was hard:** Keeping first-10 short while covering stop rules; not steering the middle 80 when I already knew the step-11 answer (had to run from the brief, not memory); separating "approved as draft" from "approved to send."

**What I will learn next on my own:** **Chapter 4 architecture** — where these files sit in one picture (surface, model, tools, knowledge) so Draft 2's Runtime needs and step 16's diagram agree.