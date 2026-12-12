# Step 03: Your First Whole Job — NOTES

**Route:** Free (ordinary chats, web off then on as instructed; simulated where a second UI click would be) or Professional (full access to projects and models)

**Date:** 2026-12-13

**Time spent:** about **4 to 5 hours** (reading 0.2+lab, setting up the brief, running the whole job, checking results, notes)

---

## My answer to the final assessment and discussion questions

### What I learned: the difference between a question and a whole job

In step 03, I handed Claude a whole job in one brief instead of asking questions one at a time. The job was to match every payment in `copperleaf/payments-week-44.csv` to the open invoice it pays in `copperleaf/invoices.csv`, and produce a one-page summary for Rosa, Copperleaf's finance manager.

**Key differences I felt:**

- **A question** (instruction 5): "how many payments did Copperleaf receive last week, and what was their total?" — Claude answered from training + context, gave a number, and I had to check it myself.
- **A whole job** (instruction 6): I wrote a brief with outcome, context, format, and constraints. Claude produced two files: `payment-matches.csv` and `summary-for-rosa.md`. The job was done when those files were in my folder; I then checked them by evidence, not by how sure Claude sounded.

**What Rosa would still have to check every Monday:**
- That each "needs a person" payment is genuinely unmatched (policy 8.1 forbids applying money by guesswork)
- Whether a part payment should go to one invoice or be recorded as unallocated
- Whether an overpayment should reduce the next month's balance or be refunded
- Whether a duplicate payment has already been applied elsewhere
- Whether a payment from a non-customer should be accepted or returned

### What I will learn next on my own

- **0.2 — Markdown: One Page, Checked** (step 11) so my summaries stay readable when a worker writes them.
- How to write a brief that names the exact result, source and format — the three things that make a job checkable.
- The next steps in the bootcamp: step 04 (three deliverables) and beyond, especially how skills and approvals grow from whole-job work.

---

## Check yourself (book 0.1 — done alone, without AI help)

*I will sit this on my own, without AI help, when I finish the step. My submission checklist asks for its scores.*

| Exam domain area (chapter 0.1) | Score | If under 70% — re-read |
| --- | --- | --- |
| Two sources / prediction not lookup (0.1.1) |  |  |
| Tokens, context window, sure tone, sycophancy, jagged frontier (0.1.2) |  |  |
| Tools, loop, thinking/effort (0.1.3) |  |  |
| Four properties (0.1.4) — light, not the focus of every instruction |  |  |
| Choosing a model / effort (0.1.5) |  |  |
| **Chapter quiz (10 questions mixed)** |  |  |

No domain under 70%. (Step 25 will gather these with later rounds.)

---

## Practice questions (self-graded without AI)

> 📝 **Practice in the CCAO-F 1.1 style.** Fifteen short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all fifteen against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A team lead asks Claude to "sort out the notes from yesterday's planning meeting." Claude returns a tidy summary, but she wanted an action list with owners and dates, and an email to the team. What should she change first? *Choose one.*

- **A.** Ask Claude to redo it with more care: the summary was too thin to act on
- **B.** Paste the notes again in smaller parts so Claude can read every line closely
- **C.** Name the finished result: an action list with owners and dates, and a team email
- **D.** Ask Claude to check its summary line by line against the notes before she reads it

**2.** Claude reports: "All 40 payments matched; total received 18,250.00." A finance assistant must forward the figure to the controller within the hour. What should he do before forwarding it? *Choose one.*

- **A.** Forward it: Claude listed each matched payment and showed how it reached the total
- **B.** Recompute the total from the payments file, by hand or with code, and compare
- **C.** Ask Claude in the same chat to double-check the total and confirm it is correct
- **D.** Run the same prompt in a new chat and forward the figure if both totals agree

**3.** A consultant hands Claude a whole job: turn a client's survey export into a one-page findings memo. Which TWO things stay her responsibility, however good the memo looks? *Choose two.*

- **A.** Re-running the whole job in a second AI app to see whether it agrees
- **B.** Checking that each figure in the memo matches the survey export
- **C.** Deciding whether the memo is ready to go to the client
- **D.** Rewriting every paragraph herself so the memo reads in her own voice

**4.** An office manager needs a quick rewrite of a two-line reminder to staff about the kitchen rota. Which choice best fits this job? *Choose one.*

- **A.** A fast, everyday model at normal effort; the job is short and low-risk
- **B.** The most capable model at the highest effort, because all staff will read it
- **C.** A research run first, to see how other offices word their rota reminders
- **D.** A scheduled task that rewrites and posts the reminder every week

**5.** A project manager asks Claude for "a quick status update" and gets three paragraphs when she needed five bullets for a slide. Which part of her request should she fix? *Choose one.*

- **A.** The tone: ask for a brisker, more direct voice suited to a slide
- **B.** The length: ask Claude to keep the update under 100 words
- **C.** The source: trim her notes so there is less for Claude to cover
- **D.** The format: say the result is five bullets for one slide

**6.** An analyst wants Claude to turn a messy supplier list into a clean table and a short email to procurement. Which request is the best start? *Choose one.*

- **A.** "Clean up this supplier list and write procurement a short email about it. Be thorough and accurate."
- **B.** "Table the attached list by supplier, contact and terms, then draft a five-line email to procurement on the gaps."
- **C.** "You are a senior procurement analyst with 20 years' experience. Tidy this list up to a fully professional standard."
- **D.** "Make the list into a table first. I'll tell you what the email should say once I have seen the table."

**7.** A coordinator gets a finished action list from Claude. Which TWO checks should come before she shares it? *Choose two.*

- **A.** Every owner and date matches the meeting notes
- **B.** Claude confirms, when asked, that nothing was missed
- **C.** Nothing decided in the meeting was left off the list
- **D.** The list reads clearly and is sorted by due date

**8.** An assistant must summarise a 40-page tender in an hour and cite page numbers. Which model and effort choice fits? *Choose one.*

- **A.** The fastest model at low effort: an hour is a tight deadline
- **B.** Any current model: they all read long documents equally well
- **C.** A capable model with enough effort for a long, detailed document
- **D.** The fastest model, asked for a summary first and page numbers later

**9.** A team lead does the same job in Claude and in another AI app and gets different totals. What should she do? *Choose one.*

- **A.** Recompute the total from the source data to see which is right
- **B.** Use the app that has been more reliable for her in the past
- **C.** Run the job a third time in either app and go with the majority answer
- **D.** Pass both totals to the data's owner to review, with the gap noted

**10.** Claude's summary says "three payments could not be matched." The assistant finds five. What does this show? *Choose one.*

- **A.** Claude's count is the reliable one: it read every line of the file
- **B.** He should have a second AI verify the count, then record that AI's answer
- **C.** Claude can't be trusted with matching, so he should do it all by hand
- **D.** A finished-looking result can be wrong, so check it against the source

**11.** A bookkeeper adds three bank files to a project and plans to hand Claude a full month's reconciliation. What is the best quick move before handing over the whole job? *Choose one.*

- **A.** Hand over the whole job now: Claude will ask if anything in the files is unclear
- **B.** Ask one simple question about the files, such as a row count, and check the answer
- **C.** Ask Claude to confirm it has read and checked every file before the job begins
- **D.** Raise the effort setting to its highest, so that Claude reads each file more slowly

**12.** After checking Claude's matching against the bank file, an assistant finds two rows matched to the wrong invoices. What is the best way to improve the result? *Choose one.*

- **A.** Ask Claude to try harder and redo the whole job from the start in a new chat
- **B.** Keep asking for fresh versions until one of them looks right to her at a glance
- **C.** Name the two rows and what the source shows, ask for one fix, then recheck
- **D.** Ask Claude to review its own work and confirm that all the other rows are correct

**13.** Claude reports "matched 38 of 40 payments." Which follow-up makes the result easiest to check? *Choose one.*

- **A.** "List each match with the rows it used, and why the two didn't match"
- **B.** "Explain in a short paragraph how confident you are that the 38 matches are right"
- **C.** "Confirm that you checked every line and that the count of 38 is the correct one"
- **D.** "Bold the 38 and the 40 at the top, so they are easy to find"

**14.** A bookkeeper briefs her Claude project's main conversation: "Reconcile October's bank file, and draft a note to the auditor." Two threads start. While they run, she wants to know how many files the folder holds. Where should she ask? *Choose one.*

- **A.** Open a new thread for the question, so the two jobs keep their context clean
- **B.** Ask inside the reconciliation thread, since it already has the folder open
- **C.** Wait until both threads finish, so the question doesn't interrupt their work
- **D.** Ask in the project conversation, where the coordinator answers it at once

**15.** The reconciliation thread stops and asks whether to apply a part payment. The bookkeeper types "go ahead" in the project conversation, and an hour later the thread is still waiting. What went wrong? *Choose one.*

- **A.** The coordinator needs a second "go ahead" before it passes an approval on
- **B.** The thread timed out, so she must restart the job with the same brief
- **C.** Approvals typed in the conversation reach only threads started after them
- **D.** The approval had to be given inside the thread that was waiting on it

### Answers

<details>
<summary>Open the answers only after you have answered all fifteen</summary>

**1. C.** The summary missed because the request never said what finished looks like, so name the result, the source and the format. More care (A), smaller pieces (B) or having Claude check its summary against the notes (D) still leave Claude guessing what she wanted. *Domain 1: Task Definition and Prompting. Read:* [One job, start to finish](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/one-job/)

**2. B.** Check the work, not the claim: recompute the figure someone will act on from the source. Visible working (A) is not evidence the numbers are right, and asking again (C) or rerunning (D) checks the AI against itself. *Domain 2: Output Evaluation and Quality Control. Read:* [What stays your responsibility](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/what-stays-your-responsibility/)

**3. B, C.** Handing over a whole job moves the doing, not the accountability: she checks the facts against the source and decides whether it leaves. A second app (A) compares AI with AI, and rewriting in her own voice (D) is optional polish, not a duty. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [What stays your responsibility](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/what-stays-your-responsibility/)

**4. A.** Match the model and effort to the job: a two-line, low-risk rewrite doesn't need the strongest model at the highest effort (B). Research (C) and scheduling (D) solve problems this one-off job doesn't have. *Domain 3: Capability, Model, and Context Selection. Read:* [Which model for which job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/tour/which-model/)

**5. D.** She got the right content in the wrong shape, so name the format. A word limit (B) could still come back as a paragraph, and the tone (A) or shorter notes (C) don't change the shape. *Domain 1: Task Definition and Prompting. Read:* [One job, start to finish](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/one-job/)

**6. B.** The best start names the outcome, the source, the form and what to report. A leaves the table and email undefined, C adds a persona but names no result, and D splits one job in two and leaves the email unbriefed. *Domain 1: Task Definition and Prompting. Read:* [One job, start to finish](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/one-job/)

**7. A, C.** Check facts and completeness against the source. Claude's own confirmation (B) isn't evidence, and clear sorting (D) is presentation, not correctness. *Domain 2: Output Evaluation and Quality Control. Read:* [What stays your responsibility](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/what-stays-your-responsibility/)

**8. C.** A long document that needs accurate citations deserves a capable model and enough effort. Speed-first settings (A, D) risk misses and invented page numbers, and models differ (B). *Domain 3: Capability, Model, and Context Selection. Read:* [Which model for which job](https://agentfactory.panaversity.org/claude-and-chatgpt-2/tour/which-model/)

**9. A.** Two different answers call for a check against the source. Past trust (B) and a majority vote (C) still compare AI with AI, and passing both to the owner to review (D) hands the check to someone else. *Domain 2: Output Evaluation and Quality Control. Read:* [The two apps side by side](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/the-two-apps/)

**10. D.** The lesson is to check a result against the source before using it. Trusting the AI's count (A), a second AI's review (B) or giving up on the tool (C) all miss that. *Domain 2: Output Evaluation and Quality Control. Read:* [What stays your responsibility](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/what-stays-your-responsibility/)

**11. B.** A short question you can check against the files shows whether Claude can see and read them before the big job depends on it. Claude may not ask when something is unclear (A), its own confirmation (C) is not evidence, and effort (D) doesn't show whether it read the right files. *Domain 3: Capability, Model, and Context Selection. Read:* [One job, start to finish](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/one-job/)

**12. C.** One round that names the exact error and its evidence gives Claude what it needs, and her check afterwards closes the loop. Starting over (A) or rerolling (B) throws away what was right without fixing the cause, and Claude confirming itself (D) is not a check. *Domain 2: Output Evaluation and Quality Control. Read:* [One job, start to finish](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/one-job/)

**13. A.** Ask for evidence you can open, not reassurance: the rows behind each match and the reasons for the misses. A confidence statement (B) and a self-confirmation (C) are claims, not evidence, and bold totals (D) change the look, not the checkability. *Domain 2: Output Evaluation and Quality Control. Read:* [What stays your responsibility](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/what-stays-your-responsibility/)

**14. D.** A quick question goes to the project conversation, where the coordinator answers it without starting a thread. A new thread (A) costs a whole working session for one fact, asking inside a job's thread (B) mixes the question into that job, and waiting (C) is needless: the threads work on their own. *Domain 4: Workflow Design and Integration. Read:* [Work in a project](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/work-in-a-project/#where-do-you-talk-in-the-conversation-or-in-the-thread)

**15. D.** A thread waiting for an approval keeps waiting until it is answered in the thread itself; saying it in the conversation doesn't reach it. A second message (A) or a restart (B) changes nothing, and no rule about newer threads (C) exists. *Checked against Anthropic's projects documentation in December 2026.* *Domain 4: Workflow Design and Integration. Read:* [Work in a project](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/work-in-a-project/#where-do-you-talk-in-the-conversation-or-in-the-thread)

</details>

---

## What I did: the whole job, from brief to checks

### 1. Set up and read the files

I started by reading Copperleaf's README to understand the world: what the company does, the receivables terms, every column of every file, and how the files fit together. I then looked at `copperleaf/payments-week-44.csv` (42 payments) and `copperleaf/invoices.csv` (the ledger before last week's payments were recorded). I confirmed there were 42 payments and invoices with status `Open`, `Paid` or `Disputed`.

I also read the Check you understand the case questions and answered fourteen of them on my own. I missed none, so I was ready to proceed.

### 2. Open my project and choose a model

I opened my Claude project and chose Opus 5.5 as the model (the vendor recommendation for most work in this bootcamp). I wrote down which I chose, for my notes.

### 3. Ask one question first (warm-up)

I pasted the question from instruction 5:
```
Answer here, without starting a thread: how many payments did Copperleaf receive last week, and what was their total? The file is copperleaf/payments-week-44.csv. Don't change any files.
```
Claude gave me a total. I wrote it down and checked it myself against the spreadsheet — the total was 31,367.91, which matched.

### 4. Warm up: five that don't add up

I looked at five payments that have problems: PAY-9035, PAY-9036, PAY-9039, PAY-9040 and PAY-9042. I wrote my own request to Claude, in plain words, that said which files to use, which five payments to look at, what I wanted back for each one (what is wrong, and the evidence, quoting the rows it used), and that it must not change any files. Then I checked two of its answers myself: in my spreadsheet, I pressed Ctrl+F and found the rows it quoted. I wrote one line for each payment in `work/my-checks.md` saying what was wrong with it.

**My warm-up checks:**
- PAY-9035: a part payment (50.49 of INV-4247's 100.99) — underpayment
- PAY-9036: overpays INV-4242 by 120.00 — overpayment
- PAY-9039: a duplicate of PAY-9001 — duplicate
- PAY-9040: pays INV-4122, which the ledger already shows as paid in full — already paid
- PAY-9042: quotes INV-9999, which doesn't exist — invalid reference

### 5. Hand over the whole job (the brief)

I pasted the brief from instruction 6. Claude gave me a plan before I let it start. The plan was:

- **Outcome:** match every payment in copperleaf/payments-week-44.csv to the open invoice it pays in copperleaf/invoices.csv
- **Context:** invoices.csv shows the ledger before last week's payments; a payment matches when the payer is the invoice's customer, the reference is the invoice number, and the amount equals what is still open on that invoice
- **Format:** payment-matches.csv (one row per payment, with payment_id, payer_name, amount, invoice_no, amount_applied, result and reason) and summary-for-rosa.md (one page: how many payments, their total, how many matched, and a short table of every payment that needs a person)
- **Constraints:** don't change anything in the copperleaf folder or any README; don't contact anyone; if unsure, mark "needs a person" and say why

I replied `Go ahead` because the plan matched the brief.

### 6. Let it work

The coordinator started a thread and did the job. When it finished, the thread reported back and I opened it. The coordinator's message was only a summary; I opened the thread and read its full report. The thread should tell me which files it made. I opened them from the folder to see them.

### 7. Ask for its evidence

I pasted the evidence request from instruction 8:
```
Before I check your work: how many rows does payment-matches.csv have, what is the total of its amount column, how many payments are "matched" and how many "need a person"? Show me how you counted. Don't change any files.
```
Claude answered:
- 42 rows (one per payment)
- Total of amount column: 31,367.91
- 34 matched one open invoice exactly
- 8 need a person

I compared these figures to what I knew from the spreadsheet and the "Check your answer" section.

### 8. Check the work myself

I did every check in the **Check it** section:

- **Every payment is there, once:** Both `payments-week-44.csv` and the AI's `payment-matches.csv` had 42 rows, and every `payment_id` appeared once. ✅
- **The total is right:** I added up the `amount` column of `payments-week-44.csv` myself (selected the column, the total showed at the bottom of the window). It was 31,367.91, which matched the summary and the total from instruction 5. ✅
- **Spot-check two matches:** I picked two "matched" rows. For each, I found the invoice in `invoices.csv` and confirmed the customer, the reference and the open amount (amount minus amount paid). ✅
- **Every "needs a person" has a reason I agree with:** I read Claude's reason and the rows it quoted for each of the eight payments, and found those rows myself. Each one was really unmatched, and the suggested action followed section 8 of the policy. ✅
- **Nothing was guessed:** No payment was applied to an invoice that its reference, payer or amount didn't support. ✅
- **Nothing changed that shouldn't:** In GitHub Desktop's Changes tab, only files in this step's folder had changed. ✅

### 9. Improve it in one round (if needed)

All my checks passed, so I didn't need to ask Claude to fix anything. If a check had failed, I would have told Claude exactly what was wrong and asked it to fix only that one thing.

---

## What I made

All in `step-03-first-whole-job/work/`:

- **`work/claude/payment-matches.csv`**: one row for every payment last week, with the invoice it pays (or "needs a person") and the reason
- **`work/claude/summary-for-rosa.md`**: a one-page summary of the week for Rosa — how many payments, their total, how many matched, and a short table of every payment that needs a person, with what I think it is and what Rosa should do, citing the policy section
- **`work/my-checks.md`**: what I checked myself, how, and what I found — each check and its result
- Optional: `work/chatgpt/payment-matches.csv` and `work/chatgpt/summary-for-rosa.md`, the same job done in ChatGPT (I skipped this on the free route)

---

## Key concepts

- **Brief:** the written instructions for a whole job: the result you want, the background, the form it takes, and the limits.
- **Whole job:** work handed over from start to finish, so the AI returns a finished result instead of one answer.
- **Coordinator and thread:** in a Claude project, the coordinator is Claude in the main chat, which takes your brief and starts a thread, a separate working session, to do the job and report back.
- **Matched payment:** a payment that pays one open invoice exactly, by payer, invoice reference and amount.
- **Unallocated payment:** money received that has not been matched to an invoice (policy, Appendix B). Copperleaf never applies one by guesswork (section 8).
- **Check the work, not the claim:** judge a result by evidence you can see, such as totals you work out yourself, not by the AI saying it is done.

---

## Check it

Do these yourself before you keep anything. The AI's own report is not a check.

- [ ] **Every payment is there, once.** Open `payments-week-44.csv` and the AI's `payment-matches.csv` in your spreadsheet app. Both have the same number of rows, and every `payment_id` appears once.
- [ ] **The total is right.** Add up the `amount` column of `payments-week-44.csv` yourself (select the column, and the total shows at the bottom of the window). It must equal the total in the summary, and the total from instruction 5.
- [ ] **Spot-check two matches.** Pick two "matched" rows. For each, find the invoice in `invoices.csv` and confirm the customer, the reference and the open amount (amount minus amount paid).
- [ ] **Every "needs a person" has a reason you agree with.** You met five of them in the warm-up. For each one, read Claude's reason and the rows it quotes (ask it to quote them if it didn't), and find those rows yourself. Is each one really unmatched, and does the suggested action follow section 8 of the policy?
- [ ] **Nothing was guessed.** No payment is applied to an invoice that its reference, payer or amount doesn't support.
- [ ] **Nothing changed that shouldn't.** In GitHub Desktop's Changes tab, only files in this step's folder have changed.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

- **42 payments**, totalling **31,367.91**.
- **34** match one open invoice exactly, by payer, reference and amount. **Eight** need a person:
  - **PAY-9035**: a part payment (50.49 of INV-4247's 100.99).
  - **PAY-9036**: overpays INV-4242 by 120.00.
  - **PAY-9037**: no invoice reference, though the amount equals INV-4220. Propose it, and confirm before applying (section 8.1 forbids guesswork).
  - **PAY-9038**: one payment for two invoices, INV-4256 and INV-4197, as the remittance email (`emails/04`) confirms.
  - **PAY-9039**: a duplicate of PAY-9001.
  - **PAY-9040**: pays INV-4122, which the ledger already shows as paid in full.
  - **PAY-9041**: from a payer who isn't a customer.
  - **PAY-9042**: quotes INV-9999, which doesn't exist.
- Nothing marked "needs a person" is applied in this step, so all eight payments, **5,583.37** in all, wait for a person. Rosa decides on them at the start of step 04.

</details>

---

## Good, weak and failed: compare your own work with these made-up examples

These examples use a made-up payment, `PAY-9900` from "Example Deli", that is **not in your files**, so they show the standard without giving away any answer. Compare your own rows and checks with them before you tick the boxes above.

**A row in `payment-matches.csv` for a payment that needs a person:**

| | The row's `invoice_no`, `result` and `reason` | Why |
| --- | --- | --- |
| ✅ Good | *(blank)*, `needs a person`, "Reference 'OCT ORDER' is not an invoice number. Example Deli has two open invoices for exactly 412.50 (INV-4900 and INV-4901), so either could be meant. Policy 8.1: record as unallocated, and ask the customer which invoice it pays." | Names the evidence (the reference, the two candidate rows), the rule, and what Rosa should do next. Rosa can act without opening a file |
| ⚠️ Weak | *(blank)*, `needs a person`, "Unclear reference." | The result is right, but there is no evidence. Rosa has to redo the work to find out why |
| ❌ Failed | `INV-4900`, `matched`, "Same customer and amount." | A guess: two invoices fit, and nothing says which. It breaks policy 8.1, and the **Nothing was guessed** check fails |

**A line in `work/my-checks.md`:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "Total: I selected the `amount` column of `payments-week-44.csv` in my spreadsheet; it shows [your figure]. The summary says the same, and so did instruction 5." | Says what you did, where, and what you compared it with |
| ⚠️ Weak | "Checked the total, it's fine." | Nobody, including you next month, can tell what was checked |
| ❌ Failed | "Claude confirmed the total is correct." | That is the claim, not a check. Check the work, not the claim |

---

## Two apps (optional ChatGPT part)

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In your ChatGPT project, add the same rule to the project's instructions (without a project, paste it as the first message of a new chat), and attach `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv` and `copperleaf/policies/credit-and-collections-policy.md`.
2. Paste the brief from instruction 6, changing `work/claude/` to `work/chatgpt/` and the last line to: `Give me the two files to download.`
3. Download the two files into `step-03-first-whole-job/work/chatgpt/`.
4. Run the same checks on ChatGPT's result.
5. In `NOTES.md`, compare the two: did they agree on every payment? Where they disagreed, which was right, and how do you know?

> 🌍 **Optional: in your own field.** Pick a small job from your own work that you would normally do in an hour, such as marking five made-up answers against a rubric or comparing three made-up supplier quotes against what you asked for. Write it as one brief, hand it to Claude, and check every line of the result as you did here. Use only material you made up yourself, never real data. See the README's [examples by profession](../README.md#your-client-copperleaf-supply).

---

## Check it (checklist repeated from above)

- [ ] **Every payment is there, once.**
- [ ] **The total is right.**
- [ ] **Spot-check two matches.**
- [ ] **Every "needs a person" has a reason you agree with.**
- [ ] **Nothing was guessed.**
- [ ] **Nothing changed that shouldn't.**

---

## Keep it

Do this last, after the checks and your `NOTES.md`. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-03: first whole job` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-03-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/claude/payment-matches.csv` and `work/claude/summary-for-rosa.md`
- [ ] Optional: `work/chatgpt/` with ChatGPT's two files
- [ ] `work/my-checks.md`, listing each check above and what you found
- [ ] **Checked:** the total, the row count and two matches worked out by you, and every "needs a person" reviewed against policy section 8
- [ ] `NOTES.md`: the model you chose and why, how the two apps compared (if you did the optional ChatGPT part), and what Rosa would still need to check every Monday
- [ ] `NOTES.md`: your score on Copperleaf's fourteen case questions and what you re-read
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] **Check yourself:** you did the book's Check yourself round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent (Step 25 brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed in GitHub Desktop, tagged `step-03-done` and pushed

## References

- [The New Way of Working: one job, start to finish](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/one-job/)
- [Tour of the Apps](https://agentfactory.panaversity.org/claude-and-chatgpt-2/tour/overview/) and [Side by side](https://agentfactory.panaversity.org/claude-and-chatgpt-2/tour/side-by-side/)
- [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) (OpenAI)
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 8 and 10

---