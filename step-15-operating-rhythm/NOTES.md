# Step 15 notes: The 10-80-10 Operating Rhythm

Route: Core path
Hours: in class ___ · at home ___ · total ___   (on your own, "in class" means your build sessions)

## Where the coordinator's split plan differed from my guess in my-checks.md, and who was right

The coordinator's plan split five Monday jobs (import payments, update figures, draft reminders, check credit limits, read emails) into threads based on dependencies. My initial guess (logged in my-checks.md line "Log: my guess") assumed the reminder job and credit-limit job could run side by side since they read different files. The coordinator confirmed this was correct: the reminder job reads `figures.csv` + `customers.csv` only (no policy), while the credit-limit job reads `copperleaf/credit-limit-sheet.csv`. Both verified their file reads against their job names, so running them side by side was safe. My guess was right on the file-level dependency check; the coordinator's plan added the explicit "no job runs before its dependency is checked and reviewed" rule, which I recorded in `split-plan.md`.

## One prompt I changed before pasting it, and why

I changed the `first-10.md` intent prompt: originally I wrote "draft payment reminders for the week" but after reading chapter 3.2 I narrowed it to "draft payment reminders for the week as of Monday 2 November 2026, using policy §5.1 stage marks (7/21/35/45/60) and excluding Disputed/Paid/Credited invoices." The original was too vague — it left the as-of date, stage table, and exclusions to the worker's guess. The change matters because the one-line run's weaknesses (invented stages 7/30/60, wrong as-of date 7 Dec instead of 2 Nov, no exclusion filter) all came from that vagueness. The revised intent forces the first 10 percent to surface those three decisions before the worker starts.

## How I would put the rhythm on a schedule in Claude (and in ChatGPT, if I repeated the run there, using chapter 3.7), and what part of the rhythm a schedule can't do for me

In Claude, I would use the project task feature (or a scheduled thread in the project chat) to set the rhythm to run every Monday at 9am, starting with the first 10 percent (intent, scope, authority, review contract) as a fixed thread, then the middle 80 percent (worker runs the reminder draft) as parallel threads if no dependencies exist, and the final 10 percent (evidence review, correction, approval) as a thread that only starts after the middle 80 finishes and the person reviews. A schedule in Claude can't do the independent judgment of the final 10 percent — only a person can review evidence, fix problems where they came from, and give approval. The schedule can automate the threading and the control-total checks, but the approval gate still requires a human.

In ChatGPT, I could simulate the rhythm by running the same one-line prompt on a schedule, but ChatGPT's free route doesn't support named threads with the same precision; I could attach `first-10.md` and the policy in each chat, but the "review contract" and "authority" gates would be weaker since there's no project context holding the contract across runs. The part a schedule can't do for me in either app is the person's independent evidence review and approval — that's the whole point of the 10-80-10 rhythm: the person owns both ends.

## Check yourself (on my own, without AI)

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | | |
| 2. Output evaluation and quality control | | |
| 3. Capability, model and context selection | | |
| 4. Workflow design and integration | | |
| 5. Configuration and knowledge management | | |
| 6. Responsible use, data protection and governance | | |

## Reflection

- **What I learned:** The first 10 percent is not optional bureaucracy — it's the setup that prevents the worker from guessing intent, scope, authority, and review rules. The one-line prompt "Do this week's reminders." gave a result, but it was wrong in exactly the ways the 10-80-10 rhythm prevents: wrong as-of date, invented stage marks, no exclusion filter, draft "ready to send" without person gate. Making those four decisions before the worker starts fixes all of them at once.

- **What was hard, and how I got past it:** It was hard to articulate the four decisions in my own words without just copying the policy sections. I pushed back on my first attempt when I realized it didn't include the exclusion rules (Disputed/Paid/Credited) and the Rosa-sign authority gate. I got past it by reading chapter 3.2 first, then answering one decision at a time and recording each in `first-10.md` before moving to the next.

- **What I will learn next on my own:** I want to study chapter 3.7 more deeply on scheduling the rhythm — specifically how to set up project tasks or cloud sessions that run the rhythm on a schedule without losing the 10-80-10 gates. I also want to re-read the three-failures section (3.6) and the check-yourself round until I can name the failure type in one sentence without looking.