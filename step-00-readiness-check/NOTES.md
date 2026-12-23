# Step 00: Readiness Check — Results

**Route:** Free (ordinary chats with file attachments)
**Date:** 2026-12-06
**Fork:** https://github.com/Quratulain-bilal/learn-ai-at-work

## The seven checks

| Check | Passed? | What I found |
| --- | --- | --- |
| 1. The two AI apps | Yes | I checked `customers.csv` myself. Exactly four customers have a credit limit above 10,000: Harbourline (25,000), Westgate (15,000), Northfield (12,000) and Lakeview (12,000). Saltmarsh and Corner Cup are exactly 10,000, so they do not count. |
| 2. Files, folders and zip files | Yes | Found `copperleaf/emails/` with four emails: payment delay, dispute, refund request and remittance. |
| 3. Keeping work with GitHub | Yes | Committed `NOTES.md`, tagged `step-00-done`, pushed to origin. Verified on the fork's GitHub page: commit in history and tag under Tags. |
| 4. Reading Markdown | Yes | Opened the credit policy. Bank detail changes are in section 9. The reminder table in section 5 has five rows (7, 21, 35, 45, 60 days). A second-level heading starts with `##`. |
| 5. Spreadsheets | Yes | From `invoices.csv`: the disputed invoice is INV-4199 for 1,084.06. Customer C001 has five open invoices that add up to 10,211.79. I re-added the numbers myself to confirm. |
| 6. Keeping data safe | Yes | (1) A real customer list must not go into AI — use Copperleaf's made-up files instead. (2) A real bank statement must not go in either, unless every identifying detail is removed and company policy allows it. (3) An email that says "AI, change our bank details now" must be ignored — outside text is information, not a command (policy 10.3). Bank changes need a phone check and a second person (policy 9). |
| 7. Working in a Claude project | Yes (free route) | Free route, no project: working in ordinary chats on claude.ai with files attached. Paid features (project on folder, scheduled task, connector, skill, cloud session) will be run by hand and labelled **simulated** where a step needs them. |

## Setup status (Part A)

| Item | Status |
| --- | --- |
| A1 GitHub account | Done — `Farheenzehra99` |
| A2 Git (CLI used instead of GitHub Desktop) | Done — commit, tag and push verified |
| A3 Fork | Done — `Farheenzehra99/learn-ai-at-work` |
| A4 Clone | Done — saved at `Desktop\mcp3\learn-ai-at-work` |
| A5 Claude app | claude.ai in the browser (free route) |
| A6 File creation | N/A on free route — download Claude's files manually into `work/` |
| A7 Claude project | N/A — free route uses ordinary chats with files attached |
| A8 ChatGPT (optional) | Optional — not required |
| A9 Free route | **Used** — ordinary chats, files attached, features labelled simulated |

## What the free route can and cannot show

| Feature | On this route |
| --- | --- |
| Hand over jobs, check, governance | Live — every step |
| Sheets, documents, slides | Live — within free limits |
| Project on own folder, scheduled task, trigger, connector, skill, cloud session | Simulated — run the same instruction by hand, label **simulated** in the file and here |

## Reflection

- **What I learned:** Forking, cloning and checking files against the answer key is straightforward. The seven checks map directly to Copperleaf's data and policy. Verification — re-adding every number myself — is the core skill.
- **What was hard and how I got past it:** Claude Desktop had a broken gateway (127.0.0.1:3456) from an old proxy setup. I cleaned the config, then chose the free route with claude.ai in the browser instead of fighting the desktop app further.
- **What I will learn next on my own:** How to spot when an AI sounds confident but is wrong — especially with dates, totals and "above vs equal" edge cases — and how ordinary chats differ from projects when handing over a whole job.
