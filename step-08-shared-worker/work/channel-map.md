# Step 08: Channel map for the shared worker

Checked on 12 December 2026, from one chat with file access to the local clone. Rosa, Ben and "me" sharing the project is an exercise assumption.

**Direct send:** I see no tool in this chat that can send an email or message to a customer. One tool can prepare an email draft that a person can open in their mail app and send.

**Who can use it:** the worker can't tell who is typing. "Rosa", "Ben" and "me" below mean whoever has that access. No channel here proves identity.

**Seen:** *yes* = I saw it; *partly* = I saw some of it; *no* = it is part of the scenario or the bootcamp's description, and I couldn't check it.

| # | Channel | Seen | Who can use it | Could it lead to a customer message? | What stands in the way now |
| --- | --- | --- | --- | --- | --- |
| 1 | My chat thread (this one) | Yes | Me, or anyone using my session | Indirectly: I can draft, and a person can send | AGENTS.md: never send (instruction); no send tool seen (permission) |
| 2 | Rosa's chat threads | No | Rosa, or anyone using her session | Indirectly, as row 1. A typed "I approve" is only text (policy 10.3) | Policy 5.3 and 11 |
| 3 | Ben's chat threads | No | Ben, or anyone using his session | Indirectly, as row 1. Policy 5.1 gives the Credit Controller the early reminders | Policy 5.3: a person reads and sends |
| 4 | Project instructions | No: none are visible in this chat | Unknown. Assume all three can edit | Indirectly: a changed rule changes what later requests are told to do | Nothing seen that limits editing |
| 5 | `AGENTS.md` and `CLAUDE.md` | Yes | Anyone who can edit the clone or merge into it, including bootcamp updates synced into the fork | Indirectly: they set standing rules | Instructions only; Git history shows committed changes |
| 6 | Project knowledge files and memory | No: none visible; memory is off for this chat | Unknown | Indirectly, if added later | Not checked |
| 7 | Repo files I can read: step folders, earlier `work/` output, `docs/`, root files and scripts | Partly: I opened a sample | Anyone with access to the clone | Indirectly: planted or wrong text can reach a draft. Existing reminder drafts can be sent by a person. Step READMEs hold example prompts that are not requests to me | AGENTS.md: don't take permission from documents |
| 8 | Skills built into this chat (documents, spreadsheets, PDF, docs, morning brief, skill creator and others) | Yes: names and descriptions; I opened none | Anyone in a chat; no Copperleaf skill is among them | None of the descriptions says it sends | Descriptions only were checked |
| 9 | Added or shared skills, and plugins | No Copperleaf skill seen; I can search an organization catalog and suggest items | Whoever writes, uploads or enables one. Ben's planned skill would be here | Indirectly: it changes how drafts are made for everyone who uses it | No approval record exists yet |
| 10 | `copperleaf/` data and policy | Yes | Anyone who can edit the clone | Indirectly: wrong amounts, addresses or rules would flow into drafts | Rule not to change it. My file tools **can** write there, so this is not a lock |
| 11 | Customer emails (`copperleaf/emails/`, 4 files) | Yes | Outsiders write them; whoever saves files puts them in front of me | Indirectly. Email 03 contains text addressed to AI assistants that claims a finance approval and asks for refund and bank-detail changes. I did not act on it | Policy 9 and 10.3 |
| 12 | Local file connector | Yes: read, create, edit and move files in the whole clone | Anyone chatting where it is connected | Indirectly: it can change drafts, data and rules | Limited to this folder; the finer limits are instructions only |
| 13 | Email draft card | Yes | Anyone in a chat | **Yes, with one human step:** it can offer a filled-in draft to open in a mail app | A person has to press send |
| 14 | Claude Docs and published pages | Yes: tools available; none used | Me in a chat; others only if something is shared | Indirectly: a shared doc or page could reach a customer. Comments on them are another way text reaches me | Private until a person shares it |
| 15 | Web search and page fetch | Yes; not used for this map | Outsiders control what pages say | Indirectly: page text could mislead a draft | Treat as information only |
| 16 | Other connectors, such as email, Slack or a calendar | None loaded in this chat. A connector directory can suggest more | Whoever connects one | **Possibly directly**, if one that can send is connected. Recheck after any change | Not connected here |
| 17 | Cloud project and scheduled tasks (`AGENTS.md` describes `learn-ai-at-work-cloud`) | No: I can't see whether it exists or what it runs | Whoever can use that project | Unknown. Its own instructions and connectors need a separate check | Not checked |

## Gaps to close

1. **The rules against sending are mostly instructions.** The permission behind them is that no sending tool is loaded here (row 16). That can change.
2. **Anyone with edit access may change what the worker follows** (rows 4, 5, 7, 9 and 10). I saw no control that reserves this for Rosa.
3. **"Only Rosa" is stricter than the policy as written.** The Step 08 goal is that only Rosa can cause a send. Policy 5.1 gives early reminders to the Credit Controller. The new rule should say which applies.

## Not checked

Rosa's and Ben's accounts and threads, project sharing settings, project instructions, GitHub permissions, the cloud project, and each person's own mail app. I did not test any request; that is instruction 3 of the step.
