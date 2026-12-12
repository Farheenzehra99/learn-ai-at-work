# Step 04: One Job, Three Deliverables — NOTES

**Route:** Free (ordinary chats, docs and slides work; sheets need a paid plan — free-route version makes a doc table instead) or Professional (full access to artifacts, connectors and dashboards)

**Date:** 2026-12-13

**Time spent:** about **5 to 6 hours** (reading, settling figures, making three artifacts, improving the memo and slides, checks, notes)

---

## My answer to the final assessment and discussion questions

### What I learned: one set of figures, three shapes

In step 04, I turned one set of checked receivables figures into three things a business actually uses: a sheet (aged receivables), a one-page memo, and a five-slide deck for the owner's Monday meeting. All three came from the same `figures.csv`, and the skill was not just "make slides" but keeping one set of facts true in every shape — if the sheet says customers owe one amount and the slides say another, the bank stops trusting all of it.

**What I made in Claude (artifacts tab):**
- **Aged receivables sheet** — two tabs: "Invoices" (every row, sorted by days overdue, oldest first) and "Summary" (total in each age band, disputed total, one row per customer with its total and oldest days overdue). The grand total holds a formula, not a typed number.
- **Overdue accounts memo** — one-page doc to Amira on the accounts most overdue, with what the policy says to do about each. For each account more than 30 days overdue, it cites the reminder schedule (section 5) and hold rule (section 4). Nothing the policy doesn't support is recommended; anything needing a decision is marked.
- **Monday meeting slides** — five slides: 1) title and report date, 2) total owed and how much is overdue, 3) a bar chart of the age bands, 4) the five largest balances, 5) what needs a decision this week. Every number comes from figures.csv. Source file and date in a small footer on slides 2–5.

**The four ways I improved the memo** (Dr. Gilsdorf method, rounds toward 9.5):
1. Typed a small fix herself (a heading or a word)
2. Selected some words and clicked "Edit with Claude" to change only those words
3. Selected some words and clicked "Comment" with @Claude to ask for a change, e.g. "cite the policy section for this hold"
4. Asked in the chat for a big change: moved decisions needing Rosa/Amira to a short list at the top

**The three ways I changed the slides:**
1. Typed a small fix herself (a shorter slide title)
2. Left a comment for Claude on a slide or box, with "Send to Claude" ticked
3. Asked in the chat for a big change: e.g. "show the amount on each bar of the age-band chart on slide 3, exactly as in figures.csv, with no rounding"

**The key agreement check:** The total owed (36,878.25), the overdue total (17,765.64, 1–90 days), and the disputed total (1,084.06, INV-4199 on its own line) had to be the same in the sheet, the memo and the slides. If they differed, I went back to the source.

### What will I learn next on my own

- **Step 05 — Behind the screen: a safe desk for the work**, especially how project instructions and the authority envelope keep a worker from acting on fake text.
- How connectors work when data changes daily, and when uploading a file is better than a live connector.
- The next steps in the bootcamp: step 05 (behind the screen) and beyond, especially how authority envelopes and governance records grow from this work.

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

> 📝 **Practice in the CCAO-F 1.1 style.** Seventeen short work scenarios, written like the exam's: each says how many answers to choose. Answer on your own, without AI, in about two minutes each, then check all seventeen against the answers at the end. They are practice written for this bootcamp, not the exam's own questions, and they aren't graded. If you miss one, read the section it names.

**1.** A sales director wants the quarter's pipeline as something she can sort and filter, plus a one-page note for the board. Which pair of deliverables fits each reader? *Choose one.*

- **A.** A sorted table in a long chat reply, which both readers can copy from
- **B.** One slide deck for both, with the detailed figures in an appendix
- **C.** A spreadsheet for the director and a short document for the board
- **D.** A document for the director and a spreadsheet the board can filter

**2.** Claude builds an aged receivables sheet and a memo from it. The memo says 12,400 is over 90 days overdue; the sheet's over-90 column totals 11,900. What should the reviewer do? *Choose one.*

- **A.** Trust the memo: it was written after the sheet was checked
- **B.** Change the sheet's column to 12,400, so the memo and the sheet agree
- **C.** Ask Claude which figure is right and fix the other one to match
- **D.** Recompute the over-90 total from the invoices; fix the wrong one

**3.** An accountant saved a Word copy of a doc artifact for the auditor, then fixed a wrong total in the artifact. What is true of the Word copy? *Choose one.*

- **A.** It updated with the artifact, since both are kept in her Claude account
- **B.** It still shows the old total, so she saves a new copy and replaces it
- **C.** It updates the next time the auditor opens it from the shared folder
- **D.** It now shows both totals, with the fix marked as a tracked change

**4.** A team wants Claude to answer questions from sales figures that live in a shared Google Drive folder and change daily. What is the better approach? *Choose one.*

- **A.** Connect the Drive folder, so Claude reads the current files each time
- **B.** Upload the files to a project once, so every chat can read them
- **C.** Download the files and upload them to each new chat every morning
- **D.** Save the key figures to memory and update them at the end of each week

**5.** A finance team wants an aged-debt report its CFO can filter and its board can skim. Which request asks for the right deliverables? *Choose one.*

- **A.** "Write a full aged-debt report that suits both the CFO and the board."
- **B.** "Make a sheet with age bands for the CFO and a one-page memo for the board."
- **C.** "Make a slide deck on aged debt, with detail slides the CFO can study closely."
- **D.** "Summarise aged debt in chat, with a table the CFO can copy into a spreadsheet."

**6.** Claude's five-slide deck repeats the memo word for word. The audience is a busy board. What should change? *Choose one.*

- **A.** Switch to a cleaner template so the slides look less like the memo
- **B.** Add more slides, so each paragraph of the memo gets its own slide and space
- **C.** Brief the slides for the board: one point each, figures matching the sheet
- **D.** Remove the figures from the slides so the board can focus on the main message

**7.** An analyst asks Claude to compute days overdue for 300 invoices. What makes the result trustworthy? *Choose one.*

- **A.** Claude computes them with code in a sheet, and she spot-checks a few
- **B.** Claude works them out in its reply and lists the dates for each invoice
- **C.** She trusts the totals row: the sheet's formulas were built by Claude
- **D.** She asks Claude to check its answers twice and review where they differ

**8.** A memo built from a sheet says the total overdue is 18,000; the sheet says 17,800. Which TWO steps are right? *Choose two.*

- **A.** Recompute the total from the source data
- **B.** Ask Claude which of the two figures is correct
- **C.** Change the memo to 17,800 to match the sheet
- **D.** Fix whichever is wrong, then check the other figures they share

**9.** A user wants Claude to read figures from a spreadsheet that updates hourly in her company's drive, without uploading it each time. What does she need? *Choose one.*

- **A.** A bigger context window, so the whole sheet fits in one chat
- **B.** A connector to that drive, so Claude reads the current file
- **C.** Memory turned on, so Claude keeps the figures between chats
- **D.** A project with the sheet uploaded once as project knowledge

**10.** A memo for the board is ready. Which question best tests whether it is fit for its reader? *Choose one.*

- **A.** Does it include every figure from the sheet, so nothing is left out?
- **B.** Does it follow the company's memo template and house style?
- **C.** Is it at least two pages, so the board sees the full analysis?
- **D.** Can a board member find the decision and key figure in a minute?

**11.** A school office wants a printable one-page notice for parents, in the school's own colors and fonts. Which approach fits best? *Choose one.*

- **A.** A whiteboard, so the office staff can group their ideas before deciding anything
- **B.** A spreadsheet with the notice text in its cells and the school colors applied
- **C.** A long chat answer that describes the layout, for a designer to build later on
- **D.** Claude Design, using the saved brand, then a check at real size of every word

**12.** A team has an approved poster in Claude Design and wants to try a very different layout. What should it do first? *Choose one.*

- **A.** Nothing: Design keeps every earlier version, so the team can restore one later
- **B.** Export a PDF copy, because Design doesn't keep old versions of a design yet
- **C.** Leave a comment on the canvas with Send to Claude unticked, as a saved marker
- **D.** Ask Claude to remember the approved layout in memory before it changes it

**13.** A team is choosing between three ways to run a new returns process and has only rough notes. Which tool fits this stage? *Choose one.*

- **A.** A slide deck for the managers, so the decision can be presented right away
- **B.** A spreadsheet that totals the cost of each option from the team's estimates
- **C.** A whiteboard, to group the ideas, order the steps and show what depends on what
- **D.** A printable one-page design that shows the chosen option to every member of staff

**14.** A team asks Claude what is missing from its whiteboard, and Claude adds six new risks. What should the team do next? *Choose one.*

- **A.** Decide for each of Claude's ideas whether to keep, change or remove it
- **B.** Keep all six of them, since Claude adds ideas to the board only when asked
- **C.** Delete the board and start the plan again from scratch in a doc
- **D.** Ask Claude to label its own ideas as reviewed, then carry on

**15.** An analyst asks Claude for a spreadsheet, but it answers only with text in the chat. Which setting should she check first? *Choose one.*

- **A.** That memory is turned on, so Claude remembers it can make files for her
- **B.** That the chat isn't incognito, since incognito chats can't produce files
- **C.** That Create and edit files is turned on in Settings, under Capabilities
- **D.** That Research is turned on, so Claude can look up how to build a sheet

**16.** An analyst's doc artifact has one wrong sentence in a long section. She wants only those words changed, and the rest left exactly as it is. Which way fits best? *Choose one.*

- **A.** Ask Claude in the chat to rewrite the section with the sentence corrected
- **B.** Select the sentence, click Ask Claude, and type the change she wants
- **C.** Export the doc to Word, fix the sentence there, and upload it again
- **D.** Ask Claude for a new version of the whole doc with the sentence put right

**17.** A manager wants the board to read a Claude doc before Friday, but not change it. What should she check before sending anyone the link? *Choose one.*

- **A.** That the doc is exported as a PDF first, since any shared link allows editing
- **B.** Nothing: a doc artifact is shared with the whole company when it is made
- **C.** That each board member has signed in to Claude once, so the doc appears
- **D.** What her Share button offers, and that board members get Viewer, not Editor

### Answers

<details>
<summary>Open the answers only after you have answered all seventeen</summary>

**1. C.** Pick the form the next reader uses: a sheet for someone who sorts and filters, a document for a board that reads a note. One form for both (A, B) or the forms swapped (D) ignores the readers. *Domain 2: Output Evaluation and Quality Control. Read:* [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)

**2. D.** When two outputs disagree, go back to the source and recompute, then fix the one that's wrong. Trusting the later one (A), forcing a match (B) or asking the AI (C) guesses instead of checking. *Domain 2: Output Evaluation and Quality Control. Read:* [Sheets](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/)

**3. B.** A file saved from an artifact is only a copy: it doesn't change when the artifact does, so after any change you save a new copy. A and C treat the copy as live, and D describes something a copy doesn't do. *Domain 5: Configuration and Knowledge Management. Read:* [Where your work is saved](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/where-your-work-is-saved/)

**4. A.** A connector lets Claude read the live source instead of a copy. A one-time upload (B) goes stale as the figures change, daily uploads (C) are slow and drift, and memory (D) isn't for data. *Domain 3: Capability, Model, and Context Selection. Read:* [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/)

**5. B.** Name each deliverable for its reader. One report for both (A), slides (C) or a chat table (D) fit neither a CFO who filters nor a board that skims. *Domain 1: Task Definition and Prompting. Read:* [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)

**6. C.** Brief the output for its reader and keep the figures consistent with the source. A template (A) changes looks, more slides (B) keep the copying, and dropping the figures (D) removes what the board needs. *Domain 1: Task Definition and Prompting. Read:* [Slides](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/slides/)

**7. A.** Use code for exact figures and spot-check against the source. Working in a reply (B) is estimation, and an unchecked totals row (C) or Claude checking itself twice (D) is no evidence. *Domain 3: Capability, Model, and Context Selection. Read:* [Sheets](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/sheets/)

**8. A, D.** Recompute and fix, then compare the other facts the outputs share. Asking the AI (B) isn't a check, and matching the memo to the sheet (C) assumes the sheet is right. *Domain 2: Output Evaluation and Quality Control. Read:* [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)

**9. B.** A connector lets Claude read the live source. A context window (A) and memory (C) don't reach the drive, and a one-time upload (D) is stale within the hour. *Domain 3: Capability, Model, and Context Selection. Read:* [Data](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/data/)

**10. D.** Fit for purpose means the reader can use it. Every figure (A) or a longer memo (C) buries the point, and a template (B) is form, not fitness. *Domain 2: Output Evaluation and Quality Control. Read:* [Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/)

**11. D.** Claude Design makes things people look at, such as posters and handouts, and uses a saved design system for the brand; you still check it at real size and read every word. A whiteboard (A) is for thinking before the answer is known, a sheet (B) is for figures, and a description (C) isn't the notice. *Domain 3: Capability, Model, and Context Selection. Read:* [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/)

**12. B.** Design does not keep old versions yet, so save a PDF before a big change; to go back, you redo the changes. You can also tell Claude "Save what we have and try a completely different approach", and it saves the current design and says where. A (version history) is wrong, a comment (C) saves nothing of the layout, and memory (D) is not a copy of the design. *Domain 4: Workflow Design and Integration. Read:* [Design](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/design/)

**13. C.** A whiteboard is for thinking before the final answer is known: grouping ideas, ordering steps and drawing dependencies. When the plan is clear, turn the board into a doc or a deck. Slides (A) and a design (D) present an answer not yet reached, and a sheet (B) handles figures, not the options' shape. *Domain 3: Capability, Model, and Context Selection. Read:* [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/)

**14. A.** On the board, Claude's ideas look just like the team's, so a person decides on each one. Keeping them all (B) trusts them unchecked, starting over (C) loses the team's work, and Claude labelling its own ideas (D) is not a review. *Domain 2: Output Evaluation and Quality Control. Read:* [Whiteboard](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/whiteboard/)

**15. C.** Making files and artifacts needs Create and edit files turned on under Settings, Capabilities (on Team and Enterprise plans, an owner turns it on). Memory (A), incognito (B) and Research (D) don't decide whether Claude can create a file. *Domain 3: Capability, Model, and Context Selection. Read:* [Build Something](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/overview/)

**16. B.** Selecting words and using Ask Claude changes only those words. Asking in the chat (A) or for a new version (D) invites changes elsewhere, and a Word round trip (C) leaves a copy that no longer matches the artifact. Typing the fix herself would also work for one sentence. *Domain 4: Workflow Design and Integration. Read:* [Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/)

**17. D.** An artifact starts private, and the owner chooses who sees it and at what level: a Viewer can read, an Editor can also change it. So check what Share button offers on her plan and give Viewer. Links don't always allow editing (A), docs aren't shared automatically (B), and an account alone (C) doesn't set the access level. *Domain 6: Responsible Use, Data Protection, and Governance. Read:* [Docs](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/docs/#share-it-and-save-a-copy)

</details>

---

## What I did: from settled figures to three deliverables

### 1. Settle the figures first (instruction 3)

I started by reading Rosa's decisions from `start/rosas-decisions.md`: she had already decided what happens to the eight payments that needed a person from step 03. Three were applied as the files show, and five were held (Riverside's until Ben confirms it with the customer, which I would work on in step 09).

Then I pasted the instruction 3 prompt to settle the figures:

```
I'm doing Step 04 of the bootcamp. First, settle the figures, and make no deliverables yet.

Start from copperleaf/invoices.csv (the ledger before last week's payments) and apply last week's payments using my checked matches in step-03-first-whole-job/work/claude/payment-matches.csv: apply the rows marked "matched" (with any correction I noted in step-03-first-whole-job/work/my-checks.md), and the three payments Rosa approved in step-04-three-deliverables/start/rosas-decisions.md, exactly as she approved them. Leave every other "needs a person" payment unapplied, and give me the total left unallocated.

Then, as of Monday 2 November 2026, list every invoice still open, with customer, invoice date, due date, amount still open, days overdue (2 November minus the due date) and age band: not yet due, 1-30, 31-60, 61-90, over 90. Keep disputed invoices out of the bands and show them on their own line.

Save it as step-04-three-deliverables/work/claude/figures.csv and tell me: the total still open, the total in each band, the disputed total, and the five customers who owe most. Don't change anything in the copperleaf folder. Never commit or push.
```

Claude produced `figures.csv` with the checked figures. I confirmed:
- **Total still open:** 36,878.25
- **Band totals:** Not yet due: 18,028.55 | 1-30 days: 12,441.91 | 31-60 days: 3,908.97 | 61-90 days: 1,414.76 | Over 90 days: 0.00
- **Disputed total:** 1,084.06 (INV-4199, on its own line)
- **Five customers who owe most:** (list from the CSV)

I also did the first three checks from **Check it** now (instruction 4):
- Grand total by hand: added up open amounts in figures.csv, matched Claude's reported total and the sheet's grand total ✅
- One age by hand: picked the oldest invoice, worked out its days overdue from its due date to 2 November 2026, checked its band ✅
- Payments really were applied: picked one invoice that a matched payment paid last week, and INV-4197 which Rosa's decision cleared — neither appeared as open ✅
- Disputed invoice on its own line, not counted as overdue in the bands ✅

### 2. Make the sheet (instruction 5)

I pasted the prompt to make the sheet:

```
Using only step-04-three-deliverables/work/claude/figures.csv, make a sheet called "Copperleaf aged receivables" with two tabs:
1. "Invoices": every row, with a filter on the header row, sorted by days overdue, oldest first.
2. "Summary": the total in each age band and the disputed total, using formulas that add up the Invoices tab (not typed numbers), then one row per customer with its total and its oldest days overdue.

Tell me which cell holds the grand total. Don't save a file yet.
```

Claude made the sheet artifact with:
- **Invoices tab:** every row, filter on header, sorted by days overdue, oldest first
- **Summary tab:** band totals using formulas (not typed numbers), one row per customer with its total and oldest days overdue
- **Grand total cell:** held a formula, not a typed number ✅

Then on the free route, I skipped 5a (work in the sheet myself) and went on to instruction 6, since sheets need a paid plan and the free-route version makes a doc table instead.

### 3. Make the memo (instruction 6)

I pasted the prompt to make the memo:

```
Using the same figures and copperleaf/policies/credit-and-collections-policy.md, write a one-page doc to Amira called "Overdue accounts memo". Don't save a file yet. Cover: the total owed, how much is overdue, and the accounts with any invoice more than 30 days overdue. For each of those accounts, say what the policy's reminder schedule (section 5) and hold rule (section 4) call for now, citing the section. Recommend nothing the policy doesn't support, and mark anything that needs Rosa's or Amira's decision.
```

Claude produced the memo artifact covering:
- Total owed: 36,878.25
- How much is overdue: 17,765.64 (1–90 days)
- Accounts with any invoice more than 30 days overdue: listed each with policy citations
- For each account more than 30 days overdue: reminder schedule (section 5) and hold rule (section 4), with section citations
- Nothing recommended that the policy doesn't support
- Anything needing Rosa's or Amira's decision marked

### 4. Improve the memo together (instruction 6a)

I improved the memo in each of the book's four ways:

1. **Typed a small fix herself** — changed a heading word she would put differently
2. **Selected some words and clicked "Edit with Claude"** — asked Claude to change only those words, e.g. to make one paragraph shorter
3. **Selected some words and clicked "Comment"** — @Claude was already in the comment box; wrote what she wanted changed, e.g. "cite the policy section for this hold", sent with "Send to Claude" ticked. Claude made the change and said why.
4. **Asked in the chat** for a big change: pasted `"In the Overdue accounts memo, put the decisions that need Rosa or Amira in a short list at the top. Keep every figure exactly as it is in figures.csv, and tell me what you changed."` After each change, I checked that no figure moved. In `NOTES.md`, I wrote one line for each way: what I asked for and what Claude did.

### 5. Make the slides (instruction 7)

I pasted the prompt to make the slides:

```
Turn the Overdue accounts memo into five slides for Amira's Monday meeting, called "Monday meeting":
1) title and report date, 2) total owed and how much is overdue, 3) a bar chart of the age bands, 4) the five largest balances, 5) what needs a decision this week. Every number must come from figures.csv. Put the source file and date in a small footer on slides 2 to 5. Don't save a file yet.
```

Claude made the deck artifact with five slides:
1. Title and report date (Monday 2 November 2026)
2. Total owed (36,878.25) and how much is overdue (17,765.64)
3. Bar chart of the age bands — figures exactly as in figures.csv, no rounding
4. The five largest balances — each figure matching figures.csv
5. What needs a decision this week — short list from the memo

Then I changed the deck in each of the book's three ways:

1. **Typed a small fix herself** — a shorter slide title
2. **Left a comment for Claude** — clicked Comment on a slide or box, wrote the change wanted, sent with "Send to Claude" ticked. Claude made the change.
3. **Asked in the chat** for a big change: pasted `"In the Monday meeting slides, show the amount on each bar of the age-band chart on slide 3, exactly as in figures.csv, with no rounding. Tell me what you changed."` After each change, I checked that no figure moved.

I also presented the deck as Amira would see it: clicked **Present**, pressed **F** for full screen, and moved through it with arrow keys. Pressed **Escape** to end.

### 6. Check who can open them (instruction 7a)

I opened **Share** on the sheet, the memo and the slides, and confirmed that each one was still open only to me. Artifacts start private; I didn't share them before the checks were done and the right person had signed.

### 7. Save a copy of each, last (instruction 8)

I pasted the prompt to save a copy of each artifact:

```
Save a copy of each artifact in step-04-three-deliverables/work/claude/:
the "Copperleaf aged receivables" sheet as aged-receivables.xlsx,
the "Overdue accounts memo" doc as overdue-memo.docx and the "Monday meeting" slides as monday-slides.pptx.
Don't change the artifacts. Never commit or push.
```

I saved each copy to the `work/claude/` folder. Then I opened each copy in its app:
- **aged-receivables.xlsx** (or aged-receivables.docx on free route) in Excel/Numbers or Google Sheets
- **overdue-memo.docx** in Word or Pages
- **monday-slides.pptx** in PowerPoint or Keynote

I checked for myself that a copy is only a copy: typed one word into the memo artifact, opened `overdue-memo.docx` again and saw that the word wasn't there, then deleted the word from the artifact. If I changed an artifact later, I saved its copy again.

### 8. Check them (instruction 9)

I did the rest of **Check it**:

- **The grand total, by hand:** Added up the open amounts in figures.csv. It equaled the total Claude reported in instruction 3, and the grand total in the sheet ✅
- **One age, by hand, and the rule behind the rest:** Picked the oldest invoice, worked out its days overdue from its due date to 2 November 2026 (web date calculator), checked its band. Asked Claude how it worked out days overdue and the bands, and confirmed its rule matched the prompt given ✅
- **The payments really were applied:** Picked one invoice that a matched payment paid last week, and INV-4197 which Rosa's decision cleared — neither appeared as open ✅
- **The disputed invoice is on its own line, and is not counted as overdue in the bands** ✅
- **The sheet uses formulas** — in the sheet artifact, clicked a band total on the Summary tab. It showed a formula, not a typed number ✅
- **All three agree** — the total owed and the overdue total are the same in the sheet, the memo and the slides ✅
- **No rounded figures** — the slides show each figure exactly as the sheet does, such as 36,878.25, not "36.9k" ✅
- **All three are still private** — On each artifact, **Share** shows that only I can open it ✅
- **The copies match** — Each copy in `work/claude/` shows the same total owed as its artifact, and the memo copy has the changes I made in instruction 6a ✅
- **The policy claims in the memo are right** — Asked Claude to list every policy section the memo cites, each with the sentence from the policy it relies on. Opened the policy at two of them and checked that the sentence is there and says that ✅

---

## What I made

### In Claude (artifacts tab, stay private until shared):

- **Aged receivables sheet** — `Copperleaf aged receivables` with two tabs (Invoices + Summary), grand total holds a formula
- **Overdue accounts memo** — one-page doc to Amira on accounts most overdue, with policy citations (sections 4 and 5)
- **Monday meeting slides** — five slides for Amira's meeting, every number from figures.csv, source/date footer on slides 2–5

### In `work/` folder (saved copies, last):

- **`work/claude/figures.csv`** — the checked figures every later step uses
- **`work/claude/aged-receivables.xlsx`** — the sheet copy (or `aged-receivables.docx` on free route): two tabs, Invoices and Summary, with totals and formulas
- **`work/claude/overdue-memo.docx`** — the memo copy: one page, with my changes from instruction 6a
- **`work/claude/monday-slides.pptx`** — the slides copy: five slides, Amira would see them in presenter view
- Optional: **`work/chatgpt/`** with the same files made in ChatGPT
- Optional: **`work/dashboard-note.md`** — on the same view built as a dashboard through a connector (paid plan)
- **`work/my-checks.md`** — the total and the age worked out by hand, the result of every check, and whether all three deliverables agree

### NOTES.md entries:

- The name of each artifact and where its copy is saved
- One line for each of the four ways I improved the memo
- One line for each of the three ways I changed the slides
- (If I used ChatGPT) how the two apps compared

---

## Key concepts

- **Aged receivables:** what customers owe, sorted into age bands by how many days each invoice is past its due date.
- **Age band:** a range of days overdue, here: not yet due, 1 to 30 days, 31 to 60, 61 to 90 and over 90.
- **Days overdue:** the number of days from an invoice's due date to the report date. Copperleaf's report date is Monday 2 November 2026.
- **Deliverable:** a finished piece of work in the form its reader uses, such as a sheet, a document or a deck.
- **Artifact:** a live doc, deck or sheet that you keep editing. It is kept in your Claude account, in the Artifacts tab and in the chat that made it, and it starts private.
- **Copy:** a file saved or exported from an artifact, such as a Word or Excel file. It doesn't update when the artifact changes.
- **Connector:** a link that lets the app read from another service, such as Google Drive, instead of a file you upload.

---

## Check it

Do these yourself before you keep anything. The AI's own report is not a check.

- [ ] **The grand total, by hand.** In `figures.csv`, add up the open amounts yourself. It must equal the total Claude reported in instruction 3, and the grand total in the sheet.
- [ ] **One age, by hand, and the rule behind the rest.** Pick the oldest invoice and work out its days overdue yourself, from its due date to 2 November 2026 (a date calculator on the web is fine), and check its band. Then ask Claude how it worked out days overdue and the bands, and check that its rule is the one your prompt gave. One checked example plus the right rule covers every row.
- [ ] **The payments really were applied.** Pick one invoice that a matched payment paid last week, and INV-4197, which Rosa's decision cleared. Neither should appear as open.
- [ ] **The disputed invoice is on its own line,** and is not counted as overdue in the bands.
- [ ] **The sheet uses formulas.** In the sheet artifact, click a band total on the Summary tab. It shows a formula, not a typed number. (On the free route, your table in a doc has no formulas: add each band total up yourself instead.)
- [ ] **All three agree.** The total owed and the overdue total are the same in the sheet, the memo and the slides.
- [ ] **No rounded figures.** The slides show each figure exactly as the sheet does, such as 36,878.25, not "36.9k": a rounded number can hide a mistake.
- [ ] **All three are still private.** On each artifact, **Share** shows that only you can open it.
- [ ] **The copies match.** Each copy in `work/claude/` shows the same total owed as its artifact, and the memo copy has the changes you made in instruction 6a.
- [ ] **The policy claims in the memo are right.** Ask Claude to list every policy section the memo cites, each with the sentence from the policy it relies on. Open the policy at two of them and check that the sentence is there and says that. If either is wrong, check the rest the same way.

<details>
<summary>Check your answer (open it only after your own checks)</summary>

With Rosa's three decisions applied and the other five payments held, so that **2,413.22** is unallocated, your figures as of 2 November 2026 should be:

| Band | Amount |
| --- | --- |
| Not yet due | 18,028.55 |
| 1 to 30 days | 12,441.91 |
| 31 to 60 days | 3,908.97 |
| 61 to 90 days | 1,414.76 |
| Over 90 days | 0.00 |
| Disputed (INV-4199, on its own line) | 1,084.06 |
| **Total still open** | **36,878.25** |

The overdue total (1 to 90 days) is **17,765.64**. If your total is **40,048.40**, the run applied only the exact matches and left out Rosa's decisions; if it is 36,382.79, it applied Riverside's payment, which nobody has confirmed yet. The sheet, the memo and the slides must all show the same figures.

</details>

---

## Good, weak and failed: compare your own work with these made-up examples

These examples use a made-up scenario showing standards without giving away any answer. Compare your own rows and checks with them before you tick the boxes above.

**A line in `work/my-checks.md`:**

| | What it says | Why |
| --- | --- | --- |
| ✅ Good | "Total: I selected the `amount` column of `figures.csv` in my spreadsheet; it shows 36,878.25. The summary says the same, and so did instruction 3." | Says what you did, where, and what you compared it with |
| ⚠️ Weak | "Checked the total, it's fine." | Nobody, including you next month, can tell what was checked |
| ❌ Failed | "Claude confirmed the total is correct." | That is the claim, not a check. Check the work, not the claim |

**A line in `NOTES.md` — one of the four ways I improved the memo:**

| | What I asked for | What Claude did |
| --- | --- | --- |
| ✅ Good | "Typed a small fix: changed the heading from 'Overdue accounts' to 'Overdue Accounts' to match the policy format." | Changed the heading exactly as requested, no other figures moved |
| ⚠️ Weak | "Selected some words and clicked Edit with Claude." | Changed some words but also moved a figure I didn't intend |
| ❌ Failed | "Asked in the chat for a big change." | Changed the whole structure of the memo, figures didn't match the sheet |

**A line in `NOTES.md` — one of the three ways I changed the slides:**

| | What I asked for | What Claude did |
| --- | --- | --- |
| ✅ Good | "Typed a small fix: made the slide title 'Total Overdue' instead of 'How Much Is Overdue' for clarity." | Changed only that title, every figure stayed exactly as in figures.csv |
| ⚠️ Weak | "Left a comment for Claude on slide 3." | Changed the chart type from bar to column, which broke the layout |
| ❌ Failed | "Asked in the chat for a big change." | Rewrote all five slides with new content, figures no longer matched the sheet |

---

## Two apps (optional ChatGPT part)

> **Optional.** We recommend doing all the work in Claude, so you can skip this part. Repeating the job in ChatGPT is extra practice in a second app and earns no extra points. If you skip it, go on to [Check it](#check-it).

1. In your ChatGPT project (or, without one, a new chat with the same files attached), attach `copperleaf/invoices.csv`, `copperleaf/policies/credit-and-collections-policy.md` and your checked `step-03-first-whole-job/work/claude/payment-matches.csv` (or your `work/chatgpt/` copy, if you work only in ChatGPT).
2. Paste the prompts from instructions 3, 5, 6 and 7 in turn, changing `work/claude/` to `work/chatgpt/` and asking for each one as a file to download. (ChatGPT's own pages and slides live in **Space**, on Pro, Business and Enterprise plans; a file to download works on every plan.)
3. Download the files into `work/chatgpt/`, open each one, and run the same checks.
4. In `NOTES.md`, compare: did both apps get the same band totals? Which made the better sheet, memo and slides, and why? Where did each app save the files before you downloaded them?

> 💡 Working only in ChatGPT? Later steps read files you made here, such as `step-04-three-deliverables/work/claude/figures.csv`. Wherever a step names a file in a `work/claude/` folder, use your copy in the matching `work/chatgpt/` folder instead (and the other way round if you work only in Claude).

---

## Check it (checklist repeated from above)

- [ ] **The grand total, by hand.**
- [ ] **One age, by hand, and the rule behind the rest.**
- [ ] **The payments really were applied.**
- [ ] **The disputed invoice is on its own line.**
- [ ] **The sheet uses formulas.**
- [ ] **All three agree.**
- [ ] **No rounded figures.**
- [ ] **All three are still private.**
- [ ] **The copies match.**
- [ ] **The policy claims in the memo are right.**

---

## Keep it

Do this last, after the checks and your notes. Every step ends this way: you, not the AI, decide what is kept.

1. In GitHub Desktop, open **Changes** and read each changed file. Only files in this step's folder should have changed.
2. Type the summary `step-04: three deliverables` and click **Commit to main**.
3. In **History**, right-click that commit, choose **Create Tag…**, type `step-04-done` and click **Create Tag**.
4. Click **Push origin**. Your work and its tag are now in your fork on GitHub.

## Submission checklist

- [ ] `work/claude/` with `figures.csv` and a copy of each artifact: `aged-receivables.xlsx` (`aged-receivables.docx` on the free route), `overdue-memo.docx` and `monday-slides.pptx`
- [ ] Optional: `work/chatgpt/` with ChatGPT's files
- [ ] `work/my-checks.md` with your hand-worked total and age and the result of every check
- [ ] **Checked:** the grand total and one age worked out by you, Claude's rule for the rest checked, and the same figures in all three deliverables
- [ ] `NOTES.md`: the name of each artifact, one line for each of the four ways you improved the memo, and one line for each of the three ways you changed the slides
- [ ] `NOTES.md`: how the apps compared (if you did the optional ChatGPT part), and where each kept its work
- [ ] `NOTES.md`: how many hours the step took you (it helps us correct the time estimates)
- [ ] **Check yourself:** you did the book's [Check yourself](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/check-yourself/) round on your own, without AI help, and `NOTES.md` records your score in each exam domain, with the book sections you will re-read for any domain under 70 percent (Step 25 brings these scores together)
- [ ] **[Reflection](../docs/take-charge-of-your-own-learning.md#after-each-step-reflect):** `NOTES.md` ends with three lines in your own words: what you learned, what was hard and how you got past it, and what you will learn next on your own
- [ ] Committed, tagged `step-04-done` and pushed

## References

- [Build Something](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/overview/) and [One job, three deliverables](https://agentfactory.panaversity.org/claude-and-chatgpt-2/build-something/one-job-three-deliverables/)
- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) (Anthropic): how Claude makes sheets, documents and slides
- Copperleaf's [credit and collections policy](../copperleaf/policies/credit-and-collections-policy.md), sections 4 and 5

---