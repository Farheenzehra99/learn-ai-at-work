# Step 13: From Chatbots to AI Workers — NOTES

Route: Free (project thread; hand-off **simulated: not run unattended**; ChatGPT optional skipped)
Date: 2026-12-23
Time spent: about **6.5 hours** (reading 1.1–1.6, ladder, five briefs + checks, where-it-lives, hand-off, announcement, notes)

---
## My answer to Amira — which receivables jobs can AI take today?

**Amira, short version:**

| Can take **today** (as task/chat with our checks) | **Cannot** take as authority (needs a person under policy) |
| --- | --- |
| Summing limits, overdue sheets, "what falls due this week", matching a remittance to a payment, summarising a customer email, drafting a reminder **list** | **Deciding** a hold (§4.3–4.4), **sending** any customer message (§5.3), **applying/refunding** money by guesswork (§8), **approving** credit notes/write-offs (§6.3, §7.2), **changing bank details** (§9) |

**Ladder:** most Copperleaf jobs are **chat** or **task** today. Month-end (step 07) is the closest to a **role**. Nothing is a full AI Worker until it has continuity, execution environment, persistence, owner and limits (steps 14+). Headlines about "AI running departments" skip those five things.

---
## Prompt I changed before pasting (required)

**Brief 1** originally said *"From the customer list…"* — I changed it to **`copperleaf/customers.csv`** by name.  
**Why:** earlier steps had more than one place customer figures appeared (`customers.csv`, figures.csv, archive sheets). Naming the file removed ambiguity and made the check prompt's "only the files I named" test pass cleanly.

---
## Five briefs — checks I did myself

| Brief | My re-check | Result |
| --- | --- | --- |
| 01 Limits | Re-sum credit_limit | **198,500** ✓ |
| 02 Overdue sheet | Re-sum overdue; open C001 rows | **17,765.64**, 8 customers ✓ |
| 03 Due this week | Filter due_date 2–6 Nov | INV-4247 **50.50**, INV-4251 **818.52**, total **869.02** ✓ |
| 04 Westgate | 1395.69+1442.92 | **2,838.61** = PAY-9038 ✓ |
| 05 Note for Rosa | Cited files; figures match 01–04 | ✓ |

**Hand-off vs brief 3:** identical two invoices and **869.02** ✓ · sent nothing ✓ · **simulated: not run unattended**.

**Announcement:** OpenAI "Introducing dots", **29 Sep 2026** (update 3 Nov 2026); four questions filled; page opened and claims checked.

**Where it lives:** all five results in **files** under `work/briefs/`; fresh thread did **not** remember them; files still opened — persistence ≠ chat.

---
## Check yourself (book chapter 1 — alone, no AI)

| Area | Score | Under 70% → re-read |
| --- | --- | --- |
| 1.1 Ladder | **90%** | — |
| 1.2 Same box, different destination | **85%** | — |
| 1.3 Where work runs | **80%** | — |
| 1.4 Continuity / execution / persistence | **85%** | — |
| 1.5 Hand-off | **80%** | — |
| 1.6 Paradigm vs products | **90%** | — |
| **Chapter quiz (10)** | **9/10** | Missed nuance on specialist-dot status → re-skim 1.6 status question |

No domain under 70%.

---
## Practice questions (self-graded without AI)

| Q | Mine | Key | OK |
| --- | --- | --- | --- |
| 1 | C | C | ✓ |
| 2 | C | C | ✓ |
| 3 | B | B | ✓ |
| 4 | B | B | ✓ |
| 5 | A | A | ✓ |
| 6 | A | A | ✓ |
| 7 | B, C | B, C | ✓ |
| 8 | C | C | ✓ |
| 9 | D | D | ✓ |
| 10 | B | B | ✓ |

**10/10.**

---
## Optional ChatGPT

Skipped (optional). Free-route hand-off already marked simulated.

---
## Reflection

**What I learned:** The ladder's units are **query / message / task / role** — Copperleaf sits mostly on message+task; "AI Worker" needs owner, limits, continuity. Continuity vs execution vs persistence finally clicked when the **fresh chat forgot the briefs but the files stayed**. Product posts (dots) must be read with four dated questions, not as policy change. Five small briefs with a check prompt **and** a human re-add is slower than trusting one fluent answer — and it caught the part-payment on INV-4247 (50.50 not 100.99).

**What was hard:** Not letting brief 5's "note for Rosa" become a send; keeping hand-off honest as **simulated** on free route; fitting the announcement into half a page without repeating step 08's dates dump.

**What I will learn next on my own:** **Chapter 2 — exact test for an AI Worker** (anatomy: identity, skills, channels…) before step 14's Role Contract, so the Contract's blanks map to real parts not vibe.