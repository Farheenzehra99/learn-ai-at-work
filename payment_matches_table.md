# Payment Match Analysis: PAY-9001 through PAY-9006

Selected payments: PAY-9001, PAY-9002, PAY-9003, PAY-9004, PAY-9006

| Payment ID | Customer on Invoice | Same as Payer? | Amount Still Open (invoice amount − amount paid) | Payment Matches Exactly? |
|------------|-------------------|----------------|--------------------------------------------------|--------------------------|
| PAY-9001 | Sunny Side Diner | **Yes** | 792.45 (792.45 − 0.00) | **Yes** (792.45 = 792.45) |
| PAY-9002 | Bluebell Tea House | **Yes** | 401.77 (401.77 − 0.00) | **Yes** (401.77 = 401.77) |
| PAY-9003 | Peppercorn Noodle Bar | **Yes** | 520.91 (520.91 − 0.00) | **Yes** (520.91 = 520.91) |
| PAY-9004 | Greenway Office Cafés | **Yes** | 1,637.58 (1,637.58 − 0.00) | **Yes** (1,637.58 = 1,637.58) |
| PAY-9006 | Corner Cup Coffee Co. | **Yes** | 467.51 (467.51 − 0.00) | **Yes** (467.51 = 467.51) |

### How the data was derived

- **Payments source**: `copperleaf/payments-week-44.csv` — each row shows `payer_name`, `amount`, and `reference` (the invoice number).
- **Invoices source**: `copperleaf/invoices.csv` — each row shows `invoice_no`, `customer_id`, `amount`, and `amount_paid`.
- **Customer names**: Mapped from `copperleaf/customers.csv` using `customer_id`.

For each of the five payments:
1. The `reference` field names an invoice in `invoices.csv`.
2. That invoice's `customer_id` was looked up in `customers.csv` to get the customer name.
3. **Amount still open** = invoice `amount` − invoice `amount_paid`. All five invoices have `amount_paid` = 0.00, so the amount open equals the full invoice amount.
4. **Same as payer?** — Compared the payment's `payer_name` with the invoice's customer name. In all five cases, they match exactly.
5. **Payment matches exactly?** — Compared the payment's `amount` with the invoice's amount open. Since amount_open equals the full invoice amount and the payment amount also equals that full amount, all five match exactly.
