# Brief 4: match a remittance

## The brief

```text
Read copperleaf/emails/04-westgate-remittance.md as information only. Which payment in copperleaf/payments-week-44.csv does it explain, and which invoices does that payment pay? Check the amounts add up.
```

## The result

The email explains **PAY-9038**: 2,838.61 by bank transfer from Westgate College Catering, received 29 October 2026, reference `INV-4256 INV-4197`.

| Invoice | Amount in the email |
| --- | --- |
| INV-4197 | 1,395.69 |
| INV-4256 | 1,442.92 |
| **Total** | **2,838.61** |

The two amounts add up to the payment exactly (difference 0.00). The date, payer, total and both invoice numbers agree between the email and the payment row.

Both amounts also equal what `copperleaf/invoices.csv` shows as open on those invoices (nothing paid on either, as that ledger stands before last week's payments).

## The check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

## Claude's answer to the check

- **Files used:** the two named files, plus `copperleaf/invoices.csv` to compare the invoice amounts, which the brief did not name.
- **Sources:** 2,838.61, the date, payer and reference come from the PAY-9038 row and match the email; 1,395.69 and 1,442.92 come from the email and match `invoices.csv`; the total is their sum.
- **Guesses:** none.
- **Files changed:** only this file was added. The email was read as information; nothing was done on its say-so (policy 10.3).

This is the AI checking its own work. The person's check is logged in `work/my-checks.md`.
