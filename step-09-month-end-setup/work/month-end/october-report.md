# Month-end receivables report

**DRAFT for Rosa to review. Nothing has been sent to anyone.**

- **Run date:** Monday 2 November 2026
- **Policy:** `copperleaf/policies/credit-and-collections-policy.md`, version 4.0 (effective 1 March 2026)
- **Inputs:** `copperleaf/invoices.csv` (187 rows), `copperleaf/payments-week-44.csv` (42 rows), `copperleaf/customers.csv` (30 rows), `step-09-month-end-setup/work/month-end/corrections.csv` (5 rows, each confirmed by a person)

## Total open

**36,382.79** across 39 open invoices, after applying payments.

## Open invoices by age (days past due date)

| Band | Total |
| --- | --- |
| Not yet due | 18,028.55 |
| 1-30 days | 11,946.45 |
| 31-60 days | 3,908.97 |
| 61-90 days | 1,414.76 |
| Over 90 days | 0.00 |

## Disputed (kept out of the bands)

**1,084.06**

| Invoice | Customer | Due | Balance |
| --- | --- | --- | --- |
| INV-4199 | Brickyard Bistro | 2026-09-30 | 1,084.06 |

## Unallocated payments (policy 8.1)

**1,917.76** held, not applied to any invoice.

| Payment | Payer | Amount | Reference | Why held |
| --- | --- | --- | --- | --- |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | INV-4122 is already paid |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | reference is not a single invoice number |
| PAY-9036 | Station Square Kiosks | 120.00 | INV-4242 | 401.05 received, 281.05 confirmed; the rest is held (8.1) |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 | INV-9999 is not in invoices.csv |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 | INV-4215 is already paid by an earlier payment (possible duplicate) |

## Five largest balances against credit limit

| Customer | Balance | Limit | % of limit |
| --- | --- | --- | --- |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | 41% |
| The Lantern Room | 6,484.91 | 7,000.00 | 93% |
| Westgate College Catering | 4,699.53 | 15,000.00 | 31% |
| Maple Court Care Home | 2,417.84 | 7,000.00 | 35% |
| Saltmarsh Inn | 2,157.01 | 10,000.00 | 22% |

## Accounts that meet the hold rule (policy 4.1)

A person approves any hold; this list only proposes.

| Customer ID | Customer | Balance | Limit | Why |
| --- | --- | --- | --- | --- |
| C001 | Harbourline Hotels Group | 10,211.79 | 25,000.00 | an invoice is 72 days overdue |

## Invoices at the 45-day final-notice stage (policy 5.1)

Draft only. The Finance Manager signs and sends any final notice, outside this worker.

| Invoice | Customer | Due | Days overdue | Balance |
| --- | --- | --- | --- | --- |
| INV-4161 | Harbourline Hotels Group | 2026-09-05 | 58 | 1,115.12 |
| INV-4141 | Harbourline Hotels Group | 2026-08-22 | 72 | 1,414.76 |

## Payments applied this run

| Payment | Invoice | Amount | Basis |
| --- | --- | --- | --- |
| PAY-9035 | INV-4247 | 50.49 | confirmed by Rosa on 2026-11-02 |
| PAY-9036 | INV-4242 | 281.05 | confirmed by Rosa on 2026-11-02 |
| PAY-9038 | INV-4197 | 1,395.69 | confirmed by Rosa on 2026-11-02 |
| PAY-9038 | INV-4256 | 1,442.92 | confirmed by Rosa on 2026-11-02 |
| PAY-9037 | INV-4220 | 495.46 | confirmed by Ben on 2026-11-02 |
| PAY-9020 | INV-4240 | 259.83 | exact match |
| PAY-9023 | INV-4227 | 186.25 | exact match |
| PAY-9024 | INV-4239 | 174.97 | exact match |
| PAY-9028 | INV-4264 | 1,318.72 | exact match |
| PAY-9034 | INV-4181 | 221.09 | exact match |
| PAY-9001 | INV-4215 | 792.45 | exact match |
| PAY-9002 | INV-4258 | 401.77 | exact match |
| PAY-9003 | INV-4216 | 520.91 | exact match |
| PAY-9004 | INV-4255 | 1,637.58 | exact match |
| PAY-9006 | INV-4260 | 467.51 | exact match |
| PAY-9008 | INV-4252 | 1,075.65 | exact match |
| PAY-9014 | INV-4243 | 852.14 | exact match |
| PAY-9021 | INV-4257 | 1,224.34 | exact match |
| PAY-9022 | INV-4200 | 1,271.27 | exact match |
| PAY-9027 | INV-4187 | 1,467.27 | exact match |
| PAY-9029 | INV-4244 | 615.76 | exact match |
| PAY-9030 | INV-4254 | 734.17 | exact match |
| PAY-9032 | INV-4228 | 156.56 | exact match |
| PAY-9007 | INV-4235 | 270.69 | exact match |
| PAY-9013 | INV-4210 | 186.43 | exact match |
| PAY-9015 | INV-4232 | 218.28 | exact match |
| PAY-9025 | INV-4236 | 773.06 | exact match |
| PAY-9005 | INV-4259 | 1,678.28 | exact match |
| PAY-9010 | INV-4226 | 1,536.39 | exact match |
| PAY-9011 | INV-4248 | 1,946.95 | exact match |
| PAY-9012 | INV-4253 | 941.76 | exact match |
| PAY-9016 | INV-4118 | 511.09 | exact match |
| PAY-9019 | INV-4246 | 765.27 | exact match |
| PAY-9031 | INV-4230 | 566.42 | exact match |
| PAY-9033 | INV-4267 | 542.52 | exact match |
| PAY-9009 | INV-4241 | 881.14 | exact match |
| PAY-9017 | INV-4229 | 469.86 | exact match |
| PAY-9018 | INV-4249 | 696.54 | exact match |
| PAY-9026 | INV-4263 | 421.62 | exact match |

## Totals check

- Bands + disputed = total open: OK
- Customer balances = total open: OK
- Applied + unallocated = payments received: OK
- Payments received 31,367.91 = applied 29,450.15 + unallocated 1,917.76
- Due dates differing from invoice date + customer terms: none
