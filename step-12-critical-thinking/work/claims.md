# Claims in the first draft on Harbourline's deliveries

File names used below:

- **figures**: `step-04-three-deliverables/work/claude/figures.csv`
- **customers**: `copperleaf/customers.csv`
- **email**: `copperleaf/emails/01-harbourline-payment-delay.md`
- **policy**: `copperleaf/policies/credit-and-collections-policy.md`

| # | Claim | Type | Evidence | Quote | Checked? |
| --- | --- | --- | --- | --- | --- |
| 1 | The position is as of 2 November 2026. | Fact from a file | `AGENTS.md`, "The client: Copperleaf Supply" | `Its world is set on Monday 2 November 2026.` | **yes** |
| 2 | Yes, stop new deliveries on credit by putting the account on hold. | Inference | policy 4.1 and 4.2; figures, INV-4141 | `4.2 While an account is on hold, no new orders are delivered on credit.`<br>`INV-4141,C001,Harbourline Hotels Group,2026-07-23,2026-08-22,1414.76,72,61-90` | **yes** |
| 3 | Rosa, the Finance Manager, decides. | Fact from a file | policy 4.3 and header table | `4.3 The Credit Controller proposes a hold. The Finance Manager approves it. For a customer whose limit is above 10,000, the Owner is told the same day.`<br>`Rosa, Finance Manager` | **yes** |
| 4 | Ben makes the proposal, as Credit Controller. | Fact from a file | `AGENTS.md`, "The client: Copperleaf Supply"; policy 4.3 | `**Ben** (credit controller)` | **yes** |
| 5 | Amira, the Owner, is told the same day because the limit is above 10,000. | Inference | policy 4.3 and header table; customers, C001 | `Amira, Owner and Managing Director`<br>`C001,Harbourline Hotels Group,Hotel group,25000,30,Active - under review,Accounts payable,accounts@harbourlinehotelsgroup.example.com` | **yes** |
| 6 | INV-4141 (1,414.76, due 22 August) is 72 days overdue. | Fact from a file | figures, INV-4141 | `INV-4141,C001,Harbourline Hotels Group,2026-07-23,2026-08-22,1414.76,72,61-90` | **yes** |
| 7 | Policy requires a hold when any invoice is more than 60 days overdue. | Fact from a file | policy 4.1 | `- any invoice is more than **60 days overdue**, or` | **yes** |
| 8 | All five open invoices are overdue. | Fact from a file | figures, the five C001 rows | `INV-4141,C001,Harbourline Hotels Group,2026-07-23,2026-08-22,1414.76,72,61-90`<br>`INV-4161,C001,Harbourline Hotels Group,2026-08-06,2026-09-05,1115.12,58,31-60`<br>`INV-4193,C001,Harbourline Hotels Group,2026-08-26,2026-09-25,2583.78,38,31-60`<br>`INV-4207,C001,Harbourline Hotels Group,2026-09-04,2026-10-04,2852.39,29,1-30`<br>`INV-4238,C001,Harbourline Hotels Group,2026-09-28,2026-10-28,2245.74,5,1-30` | **yes** |
| 9 | The five invoices total 10,211.79. | Inference (my addition) | figures, `amount_open` in the five rows of claim 8 | No line states the total. Sum: `1414.76 + 1115.12 + 2583.78 + 2852.39 + 2245.74` | **yes** |
| 10 | INV-4161 is 58 days overdue. | Fact from a file | figures, INV-4161 | `INV-4161,C001,Harbourline Hotels Group,2026-08-06,2026-09-05,1115.12,58,31-60` | **yes** |
| 11 | INV-4161 is close to passing 60 days too. | Inference (holds only if it stays unpaid) | figures, INV-4161; policy 4.1 | `INV-4161,C001,Harbourline Hotels Group,2026-08-06,2026-09-05,1115.12,58,31-60` | **yes** |
| 12 | The credit limit is not the reason: 10,211.79 is within 25,000. | Inference | customers, C001; policy 4.1; claim 9 | `C001,Harbourline Hotels Group,Hotel group,25000,30,Active - under review,Accounts payable,accounts@harbourlinehotelsgroup.example.com`<br>`- the balance is more than **10 percent over** the credit limit.` | **yes** |
| 13 | A new finance system is the cause of the delay. | Assumption (what Harbourline says) | email, first paragraph | `Thank you for your reminder. We are sorry for the delay. Our group moved to a new finance system in August and supplier payments have been held while we check our supplier records.` | **assumption** |
| 14 | Harbourline expects to pay all open invoices by the end of November. | Assumption (what Harbourline says) | email, second paragraph | `We expect to pay all open Copperleaf invoices by the end of November. If that is not possible, we would like to agree a payment plan in two parts, half in November and half in December.` | **assumption** |
| 15 | Otherwise it would like to pay half in November and half in December. | Assumption (what Harbourline says) | email, second paragraph | `If that is not possible, we would like to agree a payment plan in two parts, half in November and half in December.` | **assumption** |
| 16 | Its three hotels are fully booked through December, so it asks for deliveries to continue. | Assumption (what Harbourline says) | email, third paragraph | `Please keep our deliveries going: our three hotels are fully booked through December and we rely on your weekly orders.` | **assumption** |
| 17 | This is not yet an agreed payment plan. | Inference | email, second paragraph | `If that is not possible, we would like to agree a payment plan in two parts, half in November and half in December.` | **yes** |
| 18 | The email gives no payment dates. | Inference (too broad: it names months, not days) | email, second paragraph | `We expect to pay all open Copperleaf invoices by the end of November. If that is not possible, we would like to agree a payment plan in two parts, half in November and half in December.` | **yes** |
| 19 | Nothing in these files shows that Copperleaf accepted the plan. | Inference | the four source files | No line to quote: this rests on something not being there. | **yes** |
| 20 | Rosa may lift a hold once the cause is cleared or a written plan is agreed. | Fact from a file | policy 4.4 | `4.4 Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed.` | **yes** |
| 21 | Ben should propose the hold and seek payment of INV-4141 now, or a written plan with dates and amounts. | Inference (a recommended action) | policy 4.3 and 4.4 | `4.3 The Credit Controller proposes a hold. The Finance Manager approves it.` | **yes** |
| 22 | Any message is read and sent by a person. | Fact from a file | policy 5.3 | `5.3 No reminder may be sent by any tool automatically. A person reads and sends every customer message.` | **yes** |
| 23 | The files do not say whether Harbourline would pay up front, what losing its business would cost, or whether the 45-day final notice has gone out. | Inference | the four source files | No line to quote: this rests on something not being there. | **yes** |
