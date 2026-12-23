# Where each brief ran and where its result lives

Checked on the list of files in `work/briefs/`, before anything was committed or pushed.

**"Where it ran":** for all five, Claude did the work on Anthropic's servers, not on this computer. It read and wrote files in this computer's folder through a file connection. Where code was used, it ran on Claude's own cloud computer, on copies of the files.

| Brief | Where the work ran | Where the result is kept now |
| --- | --- | --- |
| 1. Credit limit total | Somewhere else: sum run by code on Claude's cloud computer | File in my folder: `01-credit-limit-total.md` |
| 2. Sheet for Ben | Somewhere else: sheet built by code on Claude's cloud computer | Summary as a file in my folder: `02-overdue.md`, with its input `figures-corrected.csv`. **The sheet itself, `02-overdue.xlsx`, is only a download in this chat: it is not in my folder yet** |
| 3. Due this week | Somewhere else (Claude) | File in my folder: `03-due-this-week.md` |
| 4. Westgate remittance | Somewhere else (Claude) | File in my folder: `04-westgate-remittance.md` |
| 5. Note for Rosa | Somewhere else (Claude) | File in my folder: `05-note-for-rosa.md` (a draft, not sent) |

## What would be lost if I deleted this thread

- **The sheet `02-overdue.xlsx`**, unless I download it and save it in `work/briefs/` first. The table of its results in `02-overdue.md` would remain, but not the spreadsheet or its formulas.
- **The conversation:** the questions, my choices (such as agreeing to the corrected copy) and Claude's explanations that were never written to a file. This includes the warning that step 04's `aged-receivables.xlsx` is not a real spreadsheet.
- **Claude's working copies and script** on its cloud computer. These are temporary in any case.
- **Kept:** the files listed above, `ladder.md` and this file. They are only on this computer until I commit and push them.
