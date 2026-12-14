# NOTES — Step 10: The Big Picture: From Chatbot to AI Worker

**Learner:** Farheen Zehra

---

## What I did

Completed the "big picture" step re-examining where AI work fits in the book's framework. Did the piece of Copperleaf's Monday work ("find the payments that need a person") three ways: as a chatbot question, a delegated task, and a standing responsibility. Wrote the three-ways table (`work/three-ways.md`) tracking what I typed, what came back, which rung of the ladder of interaction it used (from the Preface), and what my job became each time (asking, checking, or setting limits and reviewing). Drafted a one-page briefing for Copperleaf's owner Amira (`work/briefing-for-amira.md`) covering what is changing (ladder of interaction + five horizons, with one quoted line), where Copperleaf is today (task rung based on steps 3‑9), what the next rung would ask (role with clear limits, checks, and an accountable person), and every product claim dated and sourced. Included a second‑opinion review of the briefing. Chose a route through the book's certifications and earning ways based on my job, time, build vs manage preference, exam goal, and how I'd like to earn.

### Three ways done

| | What I typed | What came back | Rung (Preface) | My job became |
|---|---|---|---|---|
| **Chatbot question** | `Using copperleaf/payments-week-44.csv, copperleaf/invoices.csv and section 8 of the policy, list last week's payments that need a person, with the reason for each. Save nothing; just show me.` | List of 5 unallocated payments from 2026‑10‑26 to 2026‑10‑30: PAY‑9040 (Quarry Lane Café, INV‑4122 already paid), PAY‑9041 (KESTREL EVENTS LTD, reference not a single invoice number), PAY‑9036 (Station Square Kiosks, £120 remainder unallocated), PAY‑9042 (Little Fern Café, INV‑9999 not in invoices), PAY‑9039 (Sunny Side Diner, INV‑4215 already paid). No files saved, no changes made. | **Query** (bottom rung) — a single question asked of the box, returns one answer and stops. | **Asking** — I typed a question, got a result, and stopped. My job was to pose the question and check the output. |
| **Delegated task** | Same prompt in project thread with 5 input files available | Script ran: listed 5 payments, followed instructions.md, aged invoices, kept disputes out of bands, flagged holds per policy 4.1, wrote a draft report. No copperleaf/ changes, no messages sent, no commitments made. | **Task** (middle rung) — a job handed to the box with a clear start, middle and end. The box does the arithmetic and drafting, but a person must review, test by results, and approve before anything goes further. | **Checking** — I ran the setup, compared totals against step‑04 figures, verified the hold list against policy 4.1, and tested the correction rerun. My job was to check the work against known figures and approve the deltas. |
| **Standing responsibility** | *Describe, in under 200 words, how "find the payments that need a person" would work as a standing responsibility of an AI worker at Copperleaf: what would start it each week, what it would read, what it may and may not do, who checks it and who it answers to.* | Description of a weekly automated run: every Monday the worker scans payments-week‑XX.csv alongside invoices.csv, customers.csv and corrections.csv; flags every payment that cannot be matched to exactly one open invoice per policy 8 (wrong/no reference, amount mismatch, duplicate, already‑paid); lists each with ID, payer, amount, reference and reason; cross‑checks corrections.csv to exclude person‑confirmed rows; writes no files, sends no messages, makes no changes to copperleaf/. The Credit Controller reviews the list within 5 working days per policy 8.2, contacts the named customers, and decides which unallocated payments to apply or refund. Over‑limit or disputed calls escalate to the Finance Manager, then the Owner. | **Role** (top rung) — work held as a role, started by its triggers (weekly scan) rather than by someone asking each time. The box keeps doing the same job week after week, but needs clearer limits, more checks and named approvals the higher it goes. | **Setting limits and reviewing** — I defined what the worker may read (the four input files), what it may not do (apply by guesswork, edit corrections, contact customers), and who checks its output (Credit Controller, then Finance Manager, then Owner). My job became setting the rules of the role and reviewing its weekly report. |

### Briefing for Amira — key sections

**What is changing** — The book's Preface argues that the same text box now leads to very different machines. One short line sums this up: *"The box is the same; the machine behind it changes."* The ladder of interaction shows three rungs: query (bottom), task (middle), role (top). The five horizons map the change from a single agent to an autonomous economy. Copperleaf is today between the first two horizons: we have AI Workers (managed, prompted) but not yet an AI Workforce (composed, automated).

**Where Copperleaf is today** — In steps 3‑9 we ran the same "find payments needing a person" job three ways: as a chatbot question (query rung), as a delegated task (task rung — the script ran, we compared totals against step‑04 figures, verified the hold list, tested the correction rerun, and Rosa approved), and as a standing responsibility (moving toward the role rung — the job has triggers, limits and an accountable person, but still needs weekly human review). So Copperleaf is today on the task rung for recurring work: AI does the sums and drafts, a person checks and approves.

**What the next rung would ask** — The next rung (role) would ask Copperleaf to run a standing responsibility each week without a new prompt. It would need clear limits (the worker may read only the four input files; may not apply payments by guesswork, edit corrections, contact customers, or send messages), built‑in checks (each weekly run produces a report with run date, inputs, row counts and policy version at the top; totals must add up; a "check by results" test compares bands and disputed total against known figures; a human reviews unallocated payments within 5 working days), a named accountable person (the Finance Manager (Rosa) approves any hold, lifts holds, and signs off on corrections; the Owner (Amira) is told the same day for customers over limit 10,000 per policy 4.3), and a trigger (a scheduled task or skill wakes the worker every Monday morning; it does not wait for someone to type a question). If Copperleaf moved to this rung, Amira would receive a weekly report each Monday, the Credit Controller would follow up on unallocated payments, and only exceptions would need her attention.

**Claims with a date** — A table of six specific claims about AI capabilities, each with the date it was true and its source (Anthropic documentation, Claude Desktop help page; step‑09 build_report.py source code, verified by running with run date 2026‑11‑02; The AI Agent Factory, Preface, "The ladder of interaction"; Step‑09 README, "Two days of copying" case description; The AI Agent Factory, Five Horizons page; Step‑09 README, "On the free route" section). All claims above have a date and a verifiable source. Any claim without a date or source has been removed.

### Route choice

Based on my answers to the five route‑choice questions (my job is finance/accounts payable admin, I have about 8–10 hours per week, I prefer to build AI Workers/scripts, I'm aiming for CCAO-F, I'd like to earn through client work doing AI-enabled services), the book's own route that fits is:

**CCAO-F route** — Start with the CCAO-F exam (Basic Concepts + Full), which covers the foundation skills this bootcamp builds on (steps 1‑12). The core path through the bootcamp (steps 1‑12, core hours ~154‑201) prepares you for both CCAO-F and the first part of PCAO-F. Since I want to earn through client work, I will do the "From Skills to Income" route: offer AI-enabled services to clients after passing CCAO-F, using the Workers I set up in the bootcamp as case studies. The exam domains I need to focus on are Domain 4 (Workflow Design and Integration) and Domain 2 (Output Evaluation and Quality Control), as these are the ones the book says matter most for earning. Pages based on: Certification and Portfolio Roadmaps (agentfactory.panaversity.org/certification-and-portfolio-roadmaps/), From Skills to Income (agentfactory.panaversity.org/from-skills-to-income/overview/), the Five Horizons (agentfactory.panaversity.org/five-horizons/), and the Ladder of Interaction Preface (agentfactory.panaversity.org/preface/#the-ladder-of-interaction).

### Checks all passed (from the "Check it" section of step 10)

- [ ] The rungs are the book's. Each rung in `three-ways.md` matches the Preface's ladder of interaction; I checked each one against the page.
- [ ] `"Where Copperleaf is today"` is true. Everything it says Copperleaf does now is something I did in steps 3 to 9.
- [ ] Every product claim in the briefing is dated and sourced, and I opened each source.
- [ ] One page, plain words. Amira could read it in five minutes without asking what a word means.
- [ ] My route is mine. `NOTES.md` explains it in my own words, not the AI's.

### Time spent

Approximately 3–4 hours to complete the three-ways table, draft the briefing for Amira, date every product claim, choose a route, and write these notes.

### Things to re-read if any domain falls under 70%

- Preface, "The ladder of interaction" — rungs and how they differ
- Preface, "The same box, a different machine behind it" — why the box matters less than the machine
- Five Horizons page — where Copperleaf stands today and on which horizon the next rung sits
- Certification and Portfolio Roadmaps — which exam fits which route
- From Skills to Income — the four ways to earn and which fits my goal
- Step‑09 `build_report.py` and `instructions.md` — the script and rules that powered the task‑rung work
- Step‑05 `figures.csv` and `rosas-decisions.md` — the checked figures the task run compared against

---

**Reflection:** The most challenging part was keeping the three‑ways table consistent with the book's ladder while grounding each rung in what actually happened in this thread. Making the briefing for Amira fit on one page with dated, sourced claims required being very strict about what stayed and what went. Choosing a route forced me to articulate my own job, time, and goals — which was useful even beyond the assignment. The step reinforced the book's argument that the same text box can lead to very different machines, and that moving up the ladder means accepting more control, not less. I now have a clearer picture of whether I want to build Workers, manage Workers, or both — and which certification line-up makes sense for the earning path I want.

---
