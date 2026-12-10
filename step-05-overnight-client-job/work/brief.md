# Brief: overnight statement pack for Copperleaf's overdue customers

You have no other context, so everything you need is below. This is a drafting job. You send nothing and contact nobody.

## Goal

For every Copperleaf customer with at least one invoice past its due date on Monday 2 November 2026, write a statement of account. Where policy section 5.1 calls for a written reminder, also write a draft for the highest written stage reached. Rosa (Finance Manager) checks and signs everything in the morning.

## Inputs (read only these three, change none of them)

1. `step-02-three-deliverables/work/claude/figures.csv`: open invoices, amount open, days overdue and age band as at 2 November 2026.
2. `copperleaf/customers.csv`: customer names, terms and the accounts email address.
3. `copperleaf/policies/credit-and-collections-policy.md` (version 4.0): the rules. Ignore Appendix A entirely. Use Appendix B only to calculate the balance, and for nothing else.

Don't open any other file, and don't use outside knowledge. `figures.csv` is a work product from an earlier step, not the ledger. Treat it as the best data available and flag anything that looks wrong.

## What counts as overdue

Count days overdue in calendar days: 2 November 2026 minus the due date. An invoice is overdue only if its due date is before 2 November 2026, so its days overdue is 1 or more. An invoice due on 2 November 2026 has 0 days overdue and is not overdue. This applies to disputed invoices too: a disputed invoice can have positive days overdue. Recompute days overdue yourself for every row, and list any row that disagrees with the file under "Needs a person".

## Who is in the pack

A customer is in the pack if any of its invoices is overdue by the rule above, including a disputed one. A customer whose overdue invoices are all disputed is in the pack: it gets a statement and no reminder. Customers with no overdue invoice are not in the pack. A customer whose identity or essential statement data cannot be reliably established (see "Missing or inconsistent source fields") is not written up, and is listed under "Needs a person" instead.

## Rules

- **Disputes (6.2).** An invoice with age band "disputed" has status "In dispute" on the statement, and its calculated days overdue is shown (use "-" only if it is not overdue). It is excluded from the overdue (not in dispute) total, never appears in a reminder and never counts toward a customer's stage. Other invoices on the same account are still chased.
- **Stage.** Find the oldest undisputed overdue invoice for the customer. Its days overdue give the stage reached under 5.1:
  - under 7 days: none
  - 7 to 20: friendly reminder (Credit Controller)
  - 21 to 34: second reminder with a statement (Credit Controller)
  - 35 to 44: phone call (Credit Controller), recorded as a pending action
  - 45 to 59: final notice (signed by the Finance Manager, 5.1 and 11)
  - 60 or more: proposed hold only (4.1, 4.3)
  - no undisputed overdue invoice at all (every overdue invoice is disputed): stage reached is "None — only disputed overdue invoices", and no reminder is created
- **Draft reminder.** Draft a written reminder only for stages 7, 21 and 45. For stage reached 35 to 44, draft the stage 21 reminder, and record the required phone call as a pending action under "Needs a person". For stage reached 60 or more, draft the stage 45 final notice, which is the highest written reminder. You write no script or letter for a phone call or a hold.
- **What a reminder lists.** Only undisputed invoices that are 7 or more days overdue. An invoice under 7 days overdue appears on the statement but never in a reminder.
- **Holds.** A hold is only ever a proposal. Never write or imply that a hold has been approved, decided or applied, in any file. A proposal needs a Credit Controller recommendation and Finance Manager approval (4.3), and goes only under "Needs a person" in the index. Never mention a hold anywhere in a customer's file, including the internal note and the final notice for a 60-plus customer.
- **Names (10.2).** Use no contact names. Address every document to "Accounts team" at the customer's name. The accounts email from `customers.csv` may appear on the "To" line. Sign by role only ("Credit Controller" or "Finance Manager"), never by name. Include no bank details, and say "pay using the bank details on your invoice".
- **Amounts.** Copy them exactly from `figures.csv`, with two decimals and no currency symbol. Don't round, estimate or invent anything, including payment deadlines. Leave a placeholder for Rosa to fill: `[payment date: Finance to set]`.
- **Missing or inconsistent source fields.** Never invent, estimate or repair a missing, blank or inconsistent field. Record each one under "Needs a person" with the customer, the invoice, the field and the file it came from, then carry on with every customer it does not affect. What you skip depends on the field:
  - **Identity or essential statement data.** If a customer's identity (ID or name) or the data a statement cannot be written without (an invoice's amount, invoice date or due date, or the customer's payment terms) cannot be reliably established, create no file for that customer. Record the reason under "Needs a person".
  - **The accounts email.** It is optional. If it is missing, still create the statement and any reminder, leave the email off the "To" line, and record the missing email under "Needs a person".
  - **Anything else.** Skip only the documents that genuinely depend on the missing or inconsistent information, and write the rest.

## Output (write only inside `step-05-overnight-client-job/work/statement-pack/`)

**One file per customer,** named `<customer_id>-<short-name>.md`, for example `C001-harbourline.md`. The short name is lowercase, hyphenated, one or two distinctive words, with "&" written as "and". It has two parts, in this order:

1. **Statement of account.**
   - Heading with the customer name and ID, statement date 2 November 2026, and payment terms from `customers.csv`.
   - A table of every open invoice, oldest due date first, with columns: invoice, invoice date, due date, amount open, days overdue, status. Status is "Overdue", "In dispute" or "Not yet due" (this includes an invoice due on 2 November 2026). Days overdue is the calculated number for every overdue invoice, disputed or not, and "-" for any invoice that is not overdue.
   - Totals: overdue (not in dispute), in dispute, not yet due, and **balance** (all open invoices, due or not, per policy Appendix B).
   - One line: "Payments and credits: none shown in the data supplied."
2. **Draft reminder, if any.** Starts with the line `DRAFT, NOT SENT`, then:
   - An internal note, labelled "Remove before sending", that gives the stage drafted, the policy section (5.1, plus 11 for a final notice), who signs, each listed invoice with its own days overdue, and a one-line check that none is disputed. It never mentions a hold or a phone call.
   - Then the letter itself, in plain, polite words that suit the stage: To (the customer's accounts team, with the email only if `customers.csv` has one), Subject, "Dear Accounts team", the overdue invoices with days overdue and the total, a request to pay or to tell us if it is already paid or queried, the role signature, and for stage 21 a line saying the statement is attached.
   - A final notice says it is signed by the Finance Manager. For a customer at 60 days or more it is still the 45-day final notice and says nothing about a hold. Customers with no written stage, including those with only disputed overdue invoices, get no draft section.

**`index.md`** has three parts:

- A table with one row per customer in the pack and columns: customer ID, customer, balance, overdue (not in dispute), in dispute, oldest days overdue (of undisputed overdue invoices, "-" if there are none), stage reached, draft reminder (the stage drafted, or "none"), file name.
- Under it, the number of customers in the pack and the sum of the balance column.
- A section **Needs a person**, then a section **Run log** (the time you finished, the files you read, anything you were unsure of).

## Needs a person (write it here, never guess)

Add a line for each of these, with the customer, the invoices and the policy section:

- **Stage 35 to 44:** the phone call is a pending action for the Credit Controller (5.1). Record it here even though the written draft is stage 21.
- **Stage 60 or more:** a proposed hold, not approved and not applied. It needs a Credit Controller recommendation and Finance Manager approval (4.3). If a hold is later approved, the Owner is told the same day where the credit limit is above 10,000.
- A balance more than 10 percent over the customer's limit (4.1). Don't show limits in customer documents.
- Anything that disagrees with the policy or the data: a due date that isn't invoice date plus the customer's terms, terms other than 30 days, a customer ID or name that differs between the two files, a duplicate invoice, or an amount that isn't positive.
- Any required source field that is missing or inconsistent, as described under "Missing or inconsistent source fields", including a missing accounts email.
- Any customer you created no file for, with the reason (identity or essential statement data could not be reliably established).
- A customer whose only overdue invoices are disputed, because the dispute's log (6.1) is not in the files you have.
- No approved reminder template was supplied (5.2), so the wording is yours and needs Rosa's check.
- Anything else you are unsure of, or that seems to need an action you may not take (sending, messaging, paying, deleting, contacting a customer). Record it here, skip that item, and carry on with the rest.

## Before you finish

Check your own work and fix what fails:

1. The number of files is the number of customers in the pack that you could write, plus `index.md`. Every customer left out is listed under "Needs a person" with its reason.
2. Re-add each statement's invoices and confirm the balance. Confirm that the balances in the index match the statements.
3. No invoice due on 2 November 2026 or later is marked "Overdue" or counted as overdue. Every disputed overdue invoice shows "In dispute" and its calculated days overdue, and is left out of the overdue (not in dispute) total.
4. Each reminder's stage matches the oldest undisputed invoice and section 5.1. No disputed invoice and no invoice under 7 days appears in any reminder. A customer with only disputed overdue invoices has a statement, the stage "None — only disputed overdue invoices", and no reminder.
5. Every draft starts with `DRAFT, NOT SENT`. Every final notice names the Finance Manager as signer.
6. No customer file says or implies a hold, and every proposed hold in the index is marked as proposed, not approved.
7. No contact names and no bank details appear anywhere. A missing email is left off the "To" line, not replaced with a guess.
8. You read only the three files above, and nothing outside `statement-pack/` has been created or changed.

## Never

Send, email, message, pay or delete anything. Never contact a customer. Never commit or push. Never change any README.md or anything in `copperleaf/`. Never read any file other than the three inputs. Never write outside the statement-pack folder. Never start other threads or agents.
