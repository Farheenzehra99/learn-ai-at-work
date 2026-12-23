# Feature choices: Copperleaf Receivables Worker

Date: 24 December 2026. Rules are from [chapter 2.4](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/), in my words except for one short quote.

| Job (Responsibilities) | Project | Skill | Research | Code execution | Connector | Scheduled task |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Match payments | Yes | Yes, to write | No | Yes | No | Yes, weekly |
| 2. Chase overdue invoices | Yes | Yes, partly written | No | Yes | No | Yes, weekly |
| 3. Month-end report | Yes | Yes, written | No | Yes | No | Yes, monthly |
| 4. Account decisions | Yes | Yes, to write | No | Yes | No | No |
| 5. Incoming messages | Yes | Yes, to write | No | No | Later, for a live inbox | No schedule; a new message should start it |

## Why, one line per job

1. **Match payments:** a reported total needs code, because of 2.4's warning: "The model can get a long sum wrong".
2. **Chasing:** steps repeated the same way belong in a skill; `copperleaf-reminder-drafting` covers reminders, not statements or call notes.
3. **Month end:** the same files and instructions return each time, so 2.4's rule points to a project; `copperleaf-month-end` holds the steps.
4. **Account decisions:** balances and approval thresholds are numbers to work out by code; a person's case starts the job, so no schedule.
5. **Incoming messages:** 2.4 uses a connector for information kept in another app; today's emails are files in the folder, so none is needed yet.

**No job needs research:** 2.4 keeps it for questions needing many cited sources, and these jobs answer from Copperleaf's own records.

**Note:** today the local folder is reached through a Filesystem connector. A runtime that reads the folder another way would not need it.
