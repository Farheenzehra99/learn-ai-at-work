# Briefing for Amira: Where Copperleaf Stands on AI

**To:** Amira, Owner & Managing Director  
**From:** Finance AI Practitioner  
**Date:** 2 December 2026  
**Subject:** What is changing, where Copperleaf is today, and what comes next

## 1. What is changing

The book's Preface argues that the same text box now leads to very different machines. **One short line sums this up:** *"The box is the same; the machine behind it changes."* The ladder of interaction shows three rungs:

- **Query (bottom):** A single question asked of the box; it returns one answer and stops. Example: "List last week's unallocated payments."
- **Task (middle):** A job handed to the box with a clear start, middle and end. A person must review, test by results, and approve before anything goes further. Example: The month-end setup we built in step 9 — the script runs, we check the totals, Rosa approves.
- **Role (top):** Work held as a role, started by its triggers week after week, not by someone asking each time. It needs clearer limits, more checks and named approvals the higher it goes.

The **five horizons** map the change from a single agent to an autonomous economy. Copperleaf is today between the first two horizons: we have AI Workers (managed, prompted) but not yet an AI Workforce (composed, automated).

## 2. Where Copperleaf is today

In steps 3‑9 we ran the same "find payments needing a person" job three ways:

- As a **chatbot question** (ordinary chat, no files): we got a quick list of 5 unallocated payments and stopped. This is the **query** rung.
- As a **delegated task** (project thread with instructions, skill, script): the script ran, we compared totals against step‑04 figures, verified the hold list, tested the correction rerun, and Rosa approved. This is the **task** rung. The worker does the arithmetic and drafting, but a person checks and approves.
- As a **standing responsibility** (description of a weekly automated run): every Monday the worker scans `payments-week-XX.csv` alongside `invoices.csv`, `customers.csv` and `corrections.csv`; flags every payment that cannot be matched to exactly one open invoice per policy 8; lists each with ID, payer, amount, reference and reason; writes no files, sends no messages, changes nothing. The Credit Controller reviews the list within 5 working days per policy 8.2, contacts the named customers, and decides which unallocated payments to apply or refund. Over‑limit or disputed calls escalate to the Finance Manager, then the Owner. This is moving toward the **role** rung — the job has triggers, limits and an accountable person, but still needs weekly human review.

So Copperleaf is today on the **task** rung for recurring work: AI does the sums and drafts, a person checks and approves. We are not yet at a full role because the work is not yet self‑starting with its own triggers and independent approval chain.

## 3. What the next rung would ask of Copperleaf

The next rung (role) would ask Copperleaf to run a standing responsibility each week without a new prompt. It would need:

- **Clear limits:** the worker may read only the four input files; may not apply payments by guesswork, edit `corrections.csv`, contact customers, or send messages.
- **Built‑in checks:** each weekly run produces a report with run date, inputs, row counts and policy version at the top; totals must add up; a "check by results" test compares bands and disputed total against known figures; a human (Credit Controller) reviews unallocated payments within 5 working days.
- **Named accountable person:** the Finance Manager (Rosa) approves any hold, lifts holds, and signs off on corrections. The Owner (Amira) is told the same day for customers over limit 10,000 (policy 4.3).
- **Trigger:** a scheduled task or skill wakes the worker every Monday morning; it does not wait for someone to type a question.

If Copperleaf moved to this rung, Amira would receive a weekly report each Monday, the Credit Controller would follow up on unallocated payments, and only exceptions would need her attention. The AI would do the repetitive matching; the human would do the judgment and customer contact.

## 4. Claims with a date

| Claim | Date true | Source |
|---|---|---|
| "Claude Desktop can run Python scripts on the cloud computer." | December 2026 | Anthropic documentation, Claude Desktop help page |
| "Python `build_report.py` writes a draft report in markdown format." | November 2026 | Step‑09 `build_report.py` source code, verified by running with run date 2026‑11‑02 |
| "The ladder of interaction has three rungs: query, task, role." | 2024 (book publication) | *The AI Agent Factory*, Preface, "The ladder of interaction" |
| "Copperleaf's month-end report takes two days of copying between files." | November 2026 | Step‑09 README, "Two days of copying" case description |
| "AI Workers are managed; AI Workforces are composed." | 2024 (book) | *The AI Agent Factory*, Five Horizons page |
| "Free route: paste the skill's steps into an ordinary chat, mark it simulated." | 2026 (bootcamp) | Step‑09 README, "On the free route" section |

All claims above have a date and a verifiable source. Any claim without a date or source has been removed from this briefing.

---
**Bottom line for Amira:** AI is already doing Copperleaf's repetitive matching work at the **task** rung — we have a script that runs, we check its results, and Rosa approves. Moving to the **role** rung would give Amira a weekly report each Monday with minimal extra effort, because the worker would have its own triggers, limits and an approved approval chain. The technology is ready; the main change is adding the role's rules and the named person sign‑off.
