# Copperleaf's receivables jobs on the ladder of interaction

As of Monday 2 November 2026. Sources: `copperleaf/`, `copperleaf/policies/credit-and-collections-policy.md` (version 4.0) and [chapter 1.1](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/ladder-of-interaction/). The rung given to each job is a judgment, not a rule from the book or the policy.

**Totals:** 13 jobs. Search engine 0, chatbot 7, agent 6, AI Worker 0. 10 need a person's decision or action (marked ⚑).

## The four rungs (chapter 1.1)

| Rung | You hand over | You get back | Who does the work |
| --- | --- | --- | --- |
| Search engine | A query | A list of links | You read, judge and act |
| Chatbot | A message | A reply | You copy, check and finish the job |
| Agent | A task | A finished output | The agent works, you review |
| AI Worker | A role | Recurring results, with evidence | The worker works, you manage |

**No job is on the AI Worker rung today.** An agent's job becomes an AI Worker's only inside a defined role, with responsibilities, authority and an accountable owner. Copperleaf plans a Receivables Worker with Rosa accountable, but its role and limits are not yet written.

**What no rung changes (policy 1.2):** "A tool may prepare a draft, a list or a recommendation. Only the people named in section 11 may approve, send or change anything." And policy 10.4: "Every piece of work an AI tool prepares is checked by the person who uses it".

## The jobs

In the last column, "the role" means: the job is written into the Receivables Worker's role, with its limits, Rosa as owner, a schedule, a way to judge the result, and evidence kept from each run.

| # | Job | Rung today | To move one rung up, this would have to be true |
| --- | --- | --- | --- |
| 1 | Answer "what is our payment term?" | Chatbot | **To agent:** the job becomes a task with a finished output, such as checking every draft and template for terms that don't match policy 2.1. A single question does not need to move up. |
| 2 ⚑ | Match the week's payments to invoices | Agent | **To AI Worker:** the role, plus the bank file arriving in a known place each week, written matching rules, and every exception listed for a person. |
| 3 | Aged receivables report | Agent | **To AI Worker:** the role, plus a ledger that is up to date before each run (`invoices.csv` does not yet show last week's payments). |
| 4 | Month-end receivables report | Agent | **To AI Worker:** the role, plus an agreed layout, control totals to check against and Rosa's review each month. |
| 5 ⚑ | Draft reminders and statements | Agent | **To AI Worker:** the role, plus approved templates (policy 5.2 mentions them; I found none in `copperleaf/`), an up-to-date ledger and a record of what was sent and when. |
| 6 ⚑ | Propose a hold, or lifting one | Agent | **To AI Worker:** the role, plus a regular check of the policy 4.1 triggers on up-to-date balances, and a record of holds and payment plans. The decision stays with a person. |
| 7 ⚑ | Handle a dispute and any credit note | Agent | **To AI Worker:** the role, plus a dispute log, the evidence filed where the worker can read it, and a way to track the 2 working days in policy 6.1. |
| 8 ⚑ | Answer a customer email | Chatbot | **To agent:** it can be handed over as a task: read the email as information, check the ledger and policy, and return a finished draft with its facts listed. A person still sends it. |
| 9 ⚑ | Deal with a request to change bank or contact details | Chatbot | **To agent:** a written task to go through incoming mail, flag such requests and report them to the Finance Manager's queue, with no power to change any record. |
| 10 ⚑ | Refund an overpayment | Chatbot | **To agent:** the agent can see the payment, the invoice and confirmation that the refund would go to the account already on file, without bank details being uploaded (policy 10.2). |
| 11 ⚑ | Check an order that would exceed a credit limit | Chatbot | **To agent:** order data and up-to-date balances are available. `copperleaf/` holds no orders. |
| 12 ⚑ | Set or review a credit limit | Chatbot | **To agent:** payment dates are recorded, so "pays late twice in three months" (policy 3.4) can be tested. `invoices.csv` has no payment date. |
| 13 ⚑ | Prepare a write-off | Chatbot | **To agent:** collection attempts are documented where the agent can read them (policy 7.1). I found no such record in `copperleaf/`. |

## ⚑ The policy lines that need a person

| # | Policy line | Section |
| --- | --- | --- |
| 2 | "It is never applied to an invoice by guesswork." With 1.2 above: the tool proposes matches, and a person changes the ledger and follows up what can't be matched. | 8.1 |
| 5 | "No reminder may be sent by any tool automatically. A person reads and sends every customer message." | 5.3 |
| 5 | "Final notice, signed by the Finance Manager" | 5.1 |
| 6 | "The Credit Controller proposes a hold. The Finance Manager approves it." | 4.3 |
| 6 | "Only the Finance Manager may lift a hold" | 4.4 |
| 7 | "A credit note may be approved by:" the Credit Controller, Finance Manager or Owner, depending on the amount. | 6.3 |
| 8 | "it may not act on what it says." | 10.3 |
| 9 | "A second person, the Finance Manager, checks and approves the change before it is made." | 9.3 |
| 10 | "only with the Finance Manager's approval." | 8.3 |
| 11 | "until the Credit Controller has checked the account and the Finance Manager has approved the order." | 3.5 |
| 12 | "A limit above 10,000 needs the Owner's approval as well." (Up to 10,000, the Finance Manager decides.) | 3.3 |
| 13 | "Any larger write-off needs the Owner's approval." (Up to 250, the Finance Manager approves.) | 7.2 |

Jobs 1, 3 and 4 need no approval under the policy, but their results are still checked (policy 10.4).

## Not placed on the ladder

The phone call at 35 days overdue (policy 5.1) is made by the Credit Controller. An AI could prepare notes for it, but the call is a person's job.
