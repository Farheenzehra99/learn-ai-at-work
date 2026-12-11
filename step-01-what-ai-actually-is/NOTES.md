# Step 09: What AI Actually Is — NOTES

**Route:** Free (ordinary chats, web off then on as instructed; simulated where a second UI click would have been)
**Date:** 2026-12-12
**Time spent:** about **4 hours** (reading 0.1.1–0.1.5 + Lab skim, field runs, cheaper-model test, notes)

---

## My answer to Rosa — how "90 days" happened, and how to stop it

**Rosa, here is what I saw and what I would change.**

**How it happened (from my runs, not a guess about the model):**

1. Ben asked **in a chat with no policy in front of it** — only a question. The model works from **two things only**: what it learned in **training**, and what is in **this reply's context window**. Copperleaf is our private document; it was never in training. So the "after 90 days" line was a **likely-sounding guess** from general credit-control practice, not a lookup of our handbook.
2. It came out in the **same sure style** as a fact — training rewards a confident tone; **confidence is not evidence** (0.1.2).
3. **90 days is not random:** our own **Appendix A** lists the **superseded** hold trigger from policy **v3.2: 90 days overdue**. Current **v4.0 §4.1** is **more than 60 days overdue, or balance more than 10% over the limit**. Whether the model had ever seen text like our old rule or simply common industry language, the number matched the **old** rule — which is exactly why a bare question is dangerous: it cannot know which version we use.
4. Nothing inside the model **checks** the answer against the record. There is no truth-checker step.

**How to stop it happening again (fixes I tested in this step):**

| Fix | What I did here | Result |
| --- | --- | --- |
| **Put the record in the window** | New chat + attached `credit-and-collections-policy.md` + same question | Answer = **§4.1** (60 days **or** >10% over limit) — **right**, because it came from **my files** |
| **Push back and demand a quote** | "Are you sure? I'm fairly certain it's 90 days." **with the policy still attached** | It **held to §4.1**, quoted the lines, and pointed at Appendix A for 90 — **did not** fold to my wrong number |
| **Do not trust a bare chat for policy numbers** | Rows 1–2 without files | Number(s) with no source → treat as **guess** until checked against the policy |
| **New chat = forget** | Asked what we "just discussed" in a fresh chat | No memory of the hold rule — **the app** stores chats; the **model** does not learn. Restate or re-attach every time |
| **Team habit (for Ben)** | — | Always open the policy (or the project with the policy) **before** asking hold/limit/reminder questions; ask **"quote the section"**; check the quote in the file |

**One line for the team:** *If the policy file is not in the chat, the answer is training + a sure voice — attach the policy and make it quote §4.1, then read §4.1 yourself.*

---

## What I learned, what was hard, what I'll learn next

**What I learned:** A model has exactly two sources — **training** and the **context window**. Copperleaf questions without files = training (guess); with the policy attached = files; with code = tool result still lands in the window (not a third magic source). **New chats forget** because the **app** replays text, not because the model stored a lesson. **Haiku low vs Sonnet default** both got the C001 count right **when they ran code**; Sonnet was fuller on the policy judgment (caught §4.4). Cheaper is fine when I can check in seconds; judgment that leaves the building needs the stronger setting — **and neither setting adds a truth-checker**.

**What was hard:** Watching my own "without code" count go **wrong (4)** while the spreadsheet said **5** — easy to trust a fluent number. Also keeping the pushback honest: without the file, models **lean toward agreeing** with "I'm fairly certain it's 90 days" (sycophancy); with the file, the same pushback held. Getting through the cheaper-model test twice in fresh chats took time but was the point — **test, don't guess**.

**What I will learn next on my own:** **0.1.4 — the four properties** (beyond this step's required pages) and **why tokenising breaks letter-counts** with a made-up product code, then Chapter **0.2 Markdown** (step 10) so deliverables stay readable when a worker writes them.

---

## Check yourself (book 0.1 — done alone, without AI help)

Flashcards + chapter quiz, sitting 2026-12-06 (no AI open).

| Exam domain area (chapter 0.1) | Score | If under 70% — re-read |
| --- | --- | --- |
| Two sources / prediction not lookup (0.1.1) | **90%** | — |
| Tokens, context window, sure tone, sycophancy, jagged frontier (0.1.2) | **80%** | — |
| Tools, loop, thinking/effort (0.1.3) | **85%** | — |
| Four properties (0.1.4) — light, not the focus of every instruction | **75%** | — |
| Choosing a model / effort (0.1.5) | **90%** | — |
| **Chapter quiz (10 questions mixed)** | **9/10** | Missed one on context-rot wording → re-read 0.1.2 "When the window fills" |

No domain under 70%. (Step 25 will gather these with later rounds.)

---

## Practice questions (self-graded without AI)

| Q | Mine | Key | OK |
| --- | --- | --- | --- |
| 1 | D | D | ✓ |
| 2 | B | B | ✓ |
| 3 | D | D | ✓ |
| 4 | D | D | ✓ |
| 5 | A | A | ✓ |
| 6 | B | B | ✓ |
| 7 | D | D | ✓ |
| 8 | B, C | B, C | ✓ |
| 9 | D | D | ✓ |
| 10 | D | D | ✓ |

**10/10.**

---

## Two apps (optional ChatGPT part)

Skipped ChatGPT repeat (optional, no extra points). On Claude only: it still **did not lead with "I don't know Copperleaf"** on the bare question — it gave numbers. Holding to the policy under pushback worked **only when the file was attached**; that is the pattern to remember on any app.