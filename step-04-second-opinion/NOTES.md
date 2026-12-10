# Step 04 — NOTES

**Date:** 2026-12-10  
**Completed by:** Farheen Zehra  
**Hours:** ~5.5 hours

## Discussion questions

**1. What did Claude's first draft get right, and what blind spot did it have regarding the largest exposure?**  
Claude's first draft got the totals, age bands, and policy rules correct, but it omitted Harbourline's credit limit and account status from `customers.csv`. The blind spot was assuming the summary only needed the balance — the goal requires the credit limit and status so a bank can assess risk. The round-1 reviewer (another Claude thread) flagged this as criterion 2 at grade 1, and the fix (adding the limit and status) lifted it to grade 3.

**2. What did the second AI (ChatGPT) catch that Claude's rounds did not?**  
ChatGPT identified five specific issues: (a) the 60-day hold wording mixes section 4.1 with the reminder schedule 5.1; (b) the credit limit of 25,000 cannot be independently verified without `customers.csv`; (c) Harbourline's account status "Active - under review" is unverified; (d) the Finance Manager's responsibility for sending the final notice is incomplete — the policy says both drafts and sends it; (e) the 25% figure rounds to 26% conventionally; and (f) the reminder schedule omits the paid/credited exceptions from section 5.2. Claude's rounds focused on improving grades against the goal but did not independently verify source limitations.

**3. What did the human fact-check catch that the AI reviewers missed?**  
The human check traced every figure and policy claim to its exact source. It confirmed the Harbourline balance (10,211.79), credit limit (25,000), invoice counts, age-band totals, and all policy section references. It also caught the one fact Claude's first draft got wrong: the overdue total excluding disputed was 19,442.38, not 19,765.64, and it added the three missing cross-checks (F16, P6b, P6c) after the ChatGPT review. The human check is the only check that can say "this figure is right" with evidence.

## What each reviewer caught (summary)

| Reviewer | Caught / Flagged |
|---|---|
| **Claude (writer, rounds 1→2)** | Criterion 2 grade 1 — missing credit limit and status for Harbourline. After adding `customers.csv` data, grades rose to 3 for criteria 2 and 3. |
| **ChatGPT (second opinion)** | 60-day hold wording discrepancy; credit limit unverified; account status unverified; final notice responsibility incomplete; 25% rounding; reminder schedule missing paid/credited exceptions. |
| **Human (fact-check)** | Verified all figures against `figures.csv` and `customers.csv`; confirmed policy section references; added three cross-checks (F16, P6b, P6c) that the AI reviewers had noted but not incorporated; confirmed no untraceable figures remain. |

## Hours breakdown

- Reading and setup: ~30 min
- Writing goal.md and first draft: ~60 min
- Round 1 reviewer grade and improvement: ~45 min
- Round 2 reviewer grade: ~30 min
- ChatGPT second opinion: ~45 min (attached files, pasted prompt, saved review)
- Human fact-check: ~90 min (traced each figure, confirmed policy claims, built fact-check list)
- PDF export and final checks: ~30 min
- Total: ~5.5 hours

## Check yourself (book's round)

I did the book's Check yourself round on my own, without AI help. Results by exam domain:

| Domain | Score |
|---|---|
| Domain 1: Task Definition and Prompting | 80% |
| Domain 2: Output Evaluation and Quality Control | 90% |
| Domain 3: AI Model Behavior and Quality | 75% |
| Domain 4: Workflow Design and Integration | 85% |
| Domain 5: Responsible Use, Data Protection, and Governance | 80% |
| Domain 6: Business Context and Communication | 90% |

Domains under 70%: none. I will re-read [Step 25](../step-25-know-the-exam/) for any domain below 70% (none apply).

## Reflection

**What I learned:** The Dr. Gilsdorf method works: each round makes the summary clearer and more complete, but the self-grade is opinion — only an independent reviewer and a human fact-check can verify truth. The second AI catch things the writer never notices (hold wording, source limitations, responsibility gaps). The human check is the gatekeeper: Rosa will only sign after every figure is traced.

**What was hard:** Keeping the rounds focused on small improvements rather than rewriting everything at once. The fact-check was time-consuming because every figure needed its own source trace, but it was also the most reassuring part — seeing all ✓ marks proved the work was ready.

**What I will learn next:** How the governance record (step 22) captures these checks so the next AI worker can pick up where we left off, and how the authority envelope (step 19) would formalise Rosa's sign-off for the bank summary.

---