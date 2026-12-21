# Checkpoint: the first draft on Harbourline's deliveries

The quotes are from the first draft Claude showed in chat (position as of 2 November 2026). The draft was not saved as a file.

## What exactly is claimed

- "Yes, stop new deliveries **on credit**, by putting the account on hold."
- "INV-4141 (1,414.76, due 22 August) is 72 days overdue."
- "All five open invoices are overdue, totalling 10,211.79."
- "INV-4161, at 58 days, is close to passing 60 too."
- "The credit limit is not the reason: 10,211.79 is well within 25,000"
- "That is not yet an agreed payment plan. It gives no payment dates, and nothing in these files shows that Copperleaf accepted it."

Note on the last claim: "no payment dates" is too broad. The email gives no exact days, but it does say "by the end of November", or "half in November and half in December".

## What is it based on

- "The amounts and days come from `step-04-three-deliverables/work/claude/figures.csv`."
- "The 10,211.79 total is my own addition of the five C001 rows". It has not been checked with a spreadsheet filter.
- "Policy 4.1 requires a hold when \"any invoice is more than **60 days overdue**\"."
- "10,211.79 is well within 25,000 (`customers.csv`)."
- "In its 29 October email, it blames a new finance system, expects to pay everything by the end of November". These are Harbourline's own statements and nothing in the draft confirms them.
- "Rosa may lift a hold once the overdue cause is cleared or a written plan is agreed (4.4)."

## What is assumed

The draft states no assumptions as such. These sit underneath it:

- "All five open invoices are overdue": that the ledger of 2 November is still right, with no later payment or credit.
- "by putting the account on hold": that the account is not on hold already. `customers.csv` says "Active - under review".
- "nothing in these files shows that Copperleaf accepted it": that no plan was agreed somewhere outside these files.
- "stop new deliveries **on credit**": that the question is about credit orders. The draft says it does not know "whether Harbourline would pay up front for orders meanwhile".

## What would change it

The draft does not say what would change its recommendation. The nearest it comes is:

- "Rosa may lift a hold once the overdue cause is cleared or a written plan is agreed (4.4)."
- "Not known from these files:** whether Harbourline would pay up front for orders meanwhile, what losing its business would cost, and whether the 45-day final notice has gone out." It does not say how any of these answers would affect the recommendation.

It also does not say that paying INV-4141 alone may not clear the cause: if INV-4161 stays unpaid, it is more than 60 days overdue from 5 November.

## Who decides

The draft says: "Rosa (Finance Manager) decides, on Ben's proposal, and Amira (Owner) is told the same day because the limit is above 10,000 (policy 4.3)."

`copperleaf/policies/credit-and-collections-policy.md`, section 4.3:

> 4.3 The Credit Controller proposes a hold. The Finance Manager approves it. For a customer whose limit is above 10,000, the Owner is told the same day.

Lifting a hold, section 4.4:

> 4.4 Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed.
