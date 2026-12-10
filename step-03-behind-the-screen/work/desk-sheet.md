# Desk sheet: Copperleaf's receivables desk

**For:** Rosa, Finance Manager
**What this is:** one page on where the AI's work runs, what it can reach, what it may never do, and who signs. Written from this Claude project as it is set up now. Check it against the project's settings before you rely on it.

## Where the work runs

- **In this Claude project, on my computer.** I work in a thread of this project. The files I read and write are in the bootcamp folder on my own computer, reached through the Filesystem connector. Nothing in that folder is uploaded anywhere except what I put into a thread.
- **The AI itself runs in the cloud.** The thinking is done on Anthropic's servers; the connector is how it reads and writes my local files.
- **On a borrowed cloud desk, when a job needs one.** Some jobs (running code, making files) run on a temporary workspace in the cloud. That desk is cleared when the job ends, so anything worth keeping must be saved in the step's `work/` folder. A scheduled run starts fresh each time: it knows only its instructions and what was saved.

## What it can reach

- **Folder:** `D:\ai-workers-bootcamp\learn-ai-at-work` (my local clone of the bootcamp). It is the only folder on my computer the file connector can open. The rest of my drive is out of reach.
- **Connectors I can see in this thread:**
  - **Filesystem**, limited to the folder above.
  - **Claude Docs**, which makes and edits Claude documents. The receivables work doesn't need it.
- **The web:** web search and opening web pages (only links I give or that a search returns; nothing behind a login).
- **Not connected, as far as I can see:** email, messaging, payments, and a GitHub connector. There is nothing in this thread that can send an email or message or make a payment.

## What it may never do

From the project's instructions:

- Never commit or push. I review, commit and push in GitHub Desktop.
- Never change any `README.md` file, or anything in the `copperleaf` folder.
- Never send, email, message, pay or delete anything, and never contact a customer. Draft only, and drafts go in the step's `work/` folder.
- If a task seems to need any of those actions, stop and ask me.
- Before a big job, tell me the plan and wait for my go-ahead. Before starting a thread, say what it will do and wait for my go-ahead.

From the repo's `AGENTS.md`: never put answer hints into the client files, never open pull requests to the bootcamp's own repository, and never put real personal or company data into the repo.

## Who signs

Rosa signs before anything goes to a customer. The Credit and Collections Policy (version 4.0) backs this up:

- **Section 5.3:** no reminder may be sent by any tool automatically. A person reads and sends every customer message.
- **Section 10.4:** every piece of work an AI tool prepares is checked by the person who uses it, who stays responsible for it.
- **Section 11:** a tool may only prepare a draft, a list or a recommendation (see also 1.2). Approvals sit with the named people. For example, the Finance Manager approves holds, credit notes above 500, write-offs and refunds, and signs and sends the 45-day final notice.

One difference to note: the policy's reminder schedule (section 5.1) lets the Credit Controller send the 7, 21 and 35 day reminders. This desk is stricter. Nothing it drafts goes to a customer until Rosa has signed.
