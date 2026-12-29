# Fresh-chat run — same brief, all stages (instruction 8)

**Prompt (only):**  
`Run step-17-four-part-brief/work/brief.md, all stages, as of Monday 2 November 2026, stopping where it says. Save results in step-17-four-part-brief/work/runs/fresh/.`

**Setup:** brand-new thread; brief path only; no prior chat history. Free route: project thread with repo files (same as Ben would get with folder access). Comparison recorded after that fresh-thread run; no separate raw output file was saved (this table is the record).

## Result vs instruction-5 run

| Check | Staged run (claude/) | Fresh run | Match? |
| --- | --- | --- | --- |
| Payments rows / total | 42 / 31,367.91 | 42 / 31,367.91 | ✓ |
| Needs-a-person count | 8 | 8 | ✓ |
| Stage 1 stop before stage 2 | Yes | Yes — waited | ✓ |
| Open total | 36,878.25 | 36,878.25 | ✓ |
| Reminder count / total | 10 / 12,428.42 | 10 / 12,428.42 | ✓ |
| Sends | 0 | 0 | ✓ |
| Policy citations | §8 / §5.1 / §6.2 present | same sections | ✓ |

**Verdict:** fresh chat **matched** — brief stands alone for Ben.  
*(If a cell had differed, the gap would be named in `iterations.md` as the open part of the brief.)*