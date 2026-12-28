# Step 16: The Architecture in One Picture — NOTES

Route: Free (Claude files in repo; ChatGPT column optional skipped)  
Date: 2026-12-23
Time spent: about **6 hours** (read 4.1–4.8, map, move test, Draft 3, defence prep, notes)

---

## Amira’s answer — what do we lose if the AI company changes its product? (own words, &lt;300)

If Anthropic or OpenAI changes the product tomorrow, Copperleaf loses only the **rented** pieces: the model tier, the chat app, the session that runs the job, connectors UI, schedules, and product chat history. Those are rented — we rebuild setup there.

What Copperleaf **keeps** is everything **owned** below the line, because it lives in our repo, not only in the vendor’s cloud: the **Role Contract** and standing briefs, the **one approved credit policy v4.0** (KSoR), our **figures and case notes** (start of SSoR — reminder lists, corrections, decision stories), the **written authority and approval practice** (what the DSoR should enforce), and our **review contracts and evaluation known-answers**. Git history is our versions and export.

If those records had lived only in chat history or project memory, a product change would cost us our memory of the rules — that is the real risk. Because we own the records, a vendor change costs **setup time and retesting**, not the company’s knowledge. Owned means controlled (we can copy the whole folder), not that we host the AI ourselves.

When Ben and Rosa use the same worker, we must share **one** policy copy with Rosa as owner, agree who starts jobs and who approves sends, and never let anyone type an approval that only a person’s login can create.

---

## Defence (milestone 3) — talking points for the recording

Record up to 5 minutes (user records in their app; privacy checklist in SUBMITTING before share):

1. **Show the map** — `work/architecture.md` six layers + rented/owned line.  
2. **Trace one row** — KSoR: policy path → answer cites §5.1; step-10 summary is projection only.  
3. **What Copperleaf must own + how setup keeps it** — KSoR + contract + case files in **git repo** (exportable, versioned); move-test carry list proves it.  
4. **One change I made to AI’s draft** — e.g. DSoR row forced to **honest “mostly missing”** instead of pretending MCP door exists; or memory “may not keep limits.”

*Defence video: deferred per earlier instruction until user records — form link needs their file.*

---

## Prompt I changed before pasting (required)

**Instruction 3 (KSoR)** — added after “Name every copy…”:

```text
Include archive/ and any skill or step-10 summary as copies; mark which
one is authoritative and which are projections that must not win.
```

**Why:** Without marking projections, a future run could treat the one-page summary or a skill as equal to policy v4.0 (same trap as step 10’s stale sheet).

---

## Optional ChatGPT

Skipped (no extra points). 4.8 read for both vendors; ChatGPT column left marked optional in `architecture.md`.

---

## Check yourself (chapter 4 — alone, no AI)

| Area | Score | Under 70% → re-read |
| --- | --- | --- |
| 4.1 Six layers / worker = contract+records | **90%** | — |
| 4.2 KSoR one record / cite or abstain | **85%** | — |
| 4.3 Memory precedence + wipe test | **85%** | — |
| 4.4 SSoR case file rules | **80%** | — |
| 4.5 DSoR six checks | **80%** | — |
| 4.6 Rented vs owned / swap test | **95%** | — |
| 4.7 Governance rule | **85%** | — |
| 4.8 Where layers live in app | **75%** | — |
| **Chapter quiz (sample)** | **9/10** | One miss on export ≠ project instructions → skim 4.6/4.8 |

No domain under 70%.

---

## Practice questions (self-graded without AI)

| Q | Mine | Key | OK |
| --- | --- | --- | --- |
| 1 | B | B | ✓ |
| 2 | A | A | ✓ |
| 3 | C | C | ✓ |
| 4 | C | C | ✓ |
| 5 | A | A | ✓ |
| 6 | A | A | ✓ |
| 7 | A, C | A, C | ✓ |
| 8 | A | A | ✓ |
| 9 | C | C | ✓ |
| 10 | C | C | ✓ |

**10/10.**

---

## Checks — self-audit

- [x] Six layers, six verbs + rented/owned  
- [x] Every rules copy found; **v4.0 wins**  
- [x] Memory never wins over approved record  
- [x] Gaps honest (DSoR mostly missing; SSoR by hand)  
- [x] Every “keep” = file in repo  
- [x] Draft 3 change log dated  

---

## Reflection

**What I learned:** The worker is the **contract plus the records**, not the app. Rented above / owned below answers the accountant: vendor change = rebuild cables, carry the safe. Memory is a pointer; policy and case files decide. DSoR checks live in software, not in someone watching — and our setup must admit we only have written controls so far.

**What was hard:** Being honest that SSoR/DSoR are **partial** without pretending MCP exists on the free route; keeping the one-page map complete but short.

**What I will learn next on my own:** **Chapter 5 — Four-Part Brief** so every job’s first 10 is a reusable form (outcome, context, format, constraints) on top of this architecture.