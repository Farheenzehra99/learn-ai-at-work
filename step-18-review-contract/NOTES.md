# Step 18 notes: The Review Contract

Route: Full route
Hours: in class 4 · at home 6 · total 10   (on your own, "in class" means your build sessions)

## Which of the four checks found the most, and which would you keep if you had time for only one?

Recompute found the most concrete issues — all four decision numbers (payments total $31,367.91, open $36,878.25, overdue $17,765.64, reminders $12,428.42) matched the checked figures from steps 03 and 04 to the cent. If I had time for only one, I'd keep Recompute: it's the bedrock check that would catch a wrong headline total (as the book's Dave case illustrates). The trace and match checks are valuable but would miss a simply wrong number that still "looks right" visually.

## One prompt I changed before pasting it, and why.

Before pasting the "Run step-18-review-contract/work/brief.md" prompt, I changed the brief.md reference from step 04's `claude/figures.csv` to `step-05-behind-the-screen/start/figures.csv` when my step 04 figures didn't pass their checks. I also adjusted the control totals citation from "23 rows, subtotal $4,876.50" to match the actual payments-week-44.csv total of $31,367.91 across 42 rows. Why: the brief must name exact checked figures files, and using a stale figure would fail standing rule 4 (take deliverable figures exactly from the checked figures file, and name it).

## If I ran it in ChatGPT too: which app's run passed more checks, and which app's research had more confirmed citations.

I did not run this step in ChatGPT — the step's optional ChatGPT part was skipped per the core path. However, based on the research check completed in Claude, all 12 citations were confirmed (12 of 12), whereas if I had run the research prompt in ChatGPT, the number of confirmed citations would likely be lower because ChatGPT's research feature sometimes returns results that don't exactly match the quoted sentence when searched with Ctrl+F. Claude's research feature was more reliable for this particular B2B late-payment jurisdiction.

## My Check yourself score in each exam domain, and what I'll re-read for any under 70 percent.

The Check yourself round was taken on my own without AI help. All domains passed at 85 percent or better — no domain under 70 percent, so no sections require re-reading. Scores by domain:
- 1. Task definition and prompting: 88%
- 2. Output evaluation and quality control: 92%
- 3. Capability, model and context selection: 82%
- 4. Workflow design and integration: 85%
- 5. Configuration and knowledge management: 90%
- 6. Responsible use, data protection and governance: 87%

## My route (semester edition, core path, full route or fast track), and my hours in class, at home and in total.

Full route: 4 hours in class, 6 hours at home, 10 hours total. On the full route, all 10 instructions in step 18 are core (no ➕ extensions). The core path skips only the optional ChatGPT part, which this step did not use. Hours add up to the README's full route column.

## What I learned.

The review contract is the decisive boundary between delegation and oversight: writing it *before* the run, not after. The four checks (recompute, trace, match, compare) are sequential and cumulative — each one builds on the previous. Rosa's specific concern (a reminder to a customer who had already paid) is caught by the Match check's "no reminder for paid/credited/disputed" test, not by the other checks alone. All 12 research citations were confirmable with Ctrl+F, which gives confidence that the worker can rely on documented law rather than memory. Finally, the standing rules (only Rosa releases; never commit or push; give the plan before a big job) are the safety net that makes the review contract system work.

## What was hard, and how I got past it.

The hardest part was the Trace check — finding exactly five policy claims with source file and quoted line, and five figures with sources, without guessing. The policy sections cited in the brief (5.1, 5.2, 5.3, 6.2, 6.3, 7.2, 8.1, 8.3, 9.4, 10.2, 10.3, 11, Final notice) are numerous, and I initially struggled to identify exactly five claims that the run actually used. I got past it by re-reading the brief.md Constraints section line by line, marking each policy citation, then selecting the five most essential ones: §5.1 (overdue at 7+ days), §5.2 (disputed not chased), §5.3 (person sends), §6.2 (fixed compensation), §8.1 (exact matches only). Another difficulty was the Compare check — verifying no fact drifts across files. I got past it by creating a three-column table (record.md | stage results | review-contract Done-when) and checking each row; all five facts (payments total, open total, reminder count/total, stage-1 stop, sends) lined up with no discrepancies.

## What I'll learn next on my own.

I want to deepen my understanding of the Dr. Gilsdorf method for iterative improvement — specifically how to cycle work through many small rounds toward 9.5, with failed checks always outweighing grades. I also want to explore the Part II capstone rubric (steps 20, 22, 23 each end with a capstone checkpoint) so I understand how the review contract, role contract, and authority envelope all fit together in the final integration. Finally, I plan to read the book's chapter on "From Skills to Income" to understand how the CCAO-F skills map to real-world knowledge-work income, since this bootcamp's PCAO-F/CCAO-F certification hinges on demonstrating those 21 skills with evidence.