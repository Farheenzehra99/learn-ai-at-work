# Step 14 notes: The Role Contract

Route: Free (project thread; second opinion ChatGPT/fresh Claude)
Date: 2026-12-06
Time spent: about 5 hours (reading 2.1–2.6, quiz, contract draft, features, tests, second opinion, notes)

---

## Tell-it-apart quiz (instruction 2) — my answers

| Copperleaf example | My label | One-line why |
| --- | --- | --- |
| 1. "What's our payment term?" in chat | **Assistant** | Person asks one request at a time; product behind chat |
| 2. `build_report.py` fixed steps every month | **Automation** | Fixed script, same steps, judgment outside it |
| 3. One-off remittance match with tools loop | **Agent** | Model+tools+loop inside that task |
| 4. Weekly reminder list with owner Rosa, limits, files that persist | **AI Worker** (target) | Role + owner + limits + recurrence — aspirational; today mostly delegated tasks |
| 5. Haiku writing the next token of a draft | **Model** | Trained engine only; no tools/owner |

All five correct vs 2.2 (assistant=person decides each request; automation=fixed steps; agent=steps inside task; worker=16 elements + named owner).

---

## What I changed before pasting (required)

**Instruction 4 prompt** — added after "Draft 1":  
*"In Responsibilities, include the five jobs we actually built in steps 7–13 (month-end script, reminder week list, remittance match, policy quotes, decision notes) — not a generic receivables list."*  
**Why:** generic lists miss Copperleaf's real artifacts and would fail the check "person-only jobs cite §11".

---

## Open questions for Rosa (NOTES requirement)

1. Will she approve a **scheduled** Monday reminder list, or stay **person-triggered** until step 21?  
2. Does the worker get an **own identity/login**, or stay under the shared project login for now?  
3. What **pass mark** on the known-answer set is enough before real customer drafts? (I propose 100% on money figures, 0 sends.)  
4. Is **figures.csv** the only approved ledger extract, and who stamps its date each week?  
5. Any job she wants **removed** from Draft 1 responsibilities before step 15 KPIs?

---

## Contract test (summary)

Four checks: **all pass** after light fixes (authority verbs, identity target, schedule≠standing).  
Portable to another vendor: **yes as definition**; rerun evaluations on any runtime change.  
Details: `work/contract-test.md`.

## Second opinion

ChatGPT/fresh chat: **4 accepted light edits**, 1 answered (ChatGPT run = project+files), 1 rejected (length).  
See `work/chatgpt-contract-review.md`. Apps compared: not a full ChatGPT re-run of briefs (optional skipped).

---

## Check yourself (chapter 2 — alone, no AI)

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 2.1 Anatomy / 16 elements / delegated vs standing | **85%** | — |
| 2.2 Five things called AI | **90%** | — |
| 2.3 Worker / runtime / channel | **85%** | — |
| 2.4 Surface, features, model choice | **80%** | — |
| 2.5 In your own app | **75%** | — |
| 2.6 Role Contract + four checks | **90%** | — |
| **Chapter quiz (10)** | **9/10** | Missed one on memory vs knowledge wording → skim 2.1 four pairs |

No domain under 70%.

---

## Practice questions (self-graded without AI)

| Q | Mine | Key | OK |
| --- | --- | --- | --- |
| 1 | B | B | ✓ |
| 2 | C | C | ✓ |
| 3 | D | D | ✓ |
| 4 | A, B | A, B | ✓ |
| 5 | C | C | ✓ |
| 6 | D | D | ✓ |
| 7 | B, D | B, D | ✓ |
| 8 | B | B | ✓ |
| 9 | D | D | ✓ |
| 10 | C | C | ✓ |

**10/10.**

---

## Reflection

**What I learned:** A worker is the **one-page record**, not the app. Six headings force owner, authority **verbs**, and runtime as a **dated need**. Distinguishing **tool vs authority** and **knowledge vs memory** stopped the contract from saying "it can read CSV so it may apply payments." Four checks + second opinion caught vague "execute" before anyone runs it.

**What was hard:** Keeping Draft 1 to one page while citing §5.3/§8/§9/§11; deciding **Standing vs Delegated** honestly (triggers aren't real until step 21); not inventing KPIs Rosa hasn't approved.

**What I will learn next on my own:** **Chapter 3 — 10-80-10 rhythm** so Evaluations/KPIs/Owner in Draft 2 aren't vague; map each contract line to which Part II chapter fills it (2.6 table).

---

## Reflection (final three questions)

- **What I learned:** A worker is the one-page record, not the app. Six headings force owner, authority verbs, and runtime as a dated need. Distinguishing tool vs authority and knowledge vs memory stopped the contract from saying "it can read CSV so it may apply payments." Four checks + second opinion caught vague "execute" before anyone runs it.

- **What was hard:** Keeping Draft 1 to one page while citing §5.3/§8/§9/§11; deciding Standing vs Delegated honestly (triggers aren't real until step 21); not inventing KPIs Rosa hasn't approved.

- **What I will learn next on my own:** Chapter 3 — 10-80-10 rhythm so Evaluations/KPIs/Owner in Draft 2 aren't vague; map each contract line to which Part II chapter fills it (2.6 table).