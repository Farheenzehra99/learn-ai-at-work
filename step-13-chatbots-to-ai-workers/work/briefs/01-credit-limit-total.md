# Brief 1: a question

## The brief

```text
From copperleaf/customers.csv, what is the total of all customers' credit limits? Show the sum.
```

## The result

**Total of all credit limits: 198,500**, across 30 customers (C001 to C030, no ID repeated).

Source: the `credit_limit` column of `copperleaf/customers.csv`, added by code.

The sum, in customer order:

| Customers | Limits | Subtotal |
| --- | --- | --- |
| C001 to C010 | 25000 + 2500 + 3000 + 6000 + 2500 + 8000 + 10000 + 12000 + 1500 + 3000 | 73,500 |
| C011 to C020 | 4000 + 9000 + 5000 + 2000 + 7000 + 2000 + 8000 + 6000 + 15000 + 3000 | 61,000 |
| C021 to C030 | 6000 + 4000 + 5000 + 7000 + 3000 + 10000 + 12000 + 4000 + 9000 + 4000 | 64,000 |
| **All 30** | 73,500 + 61,000 + 64,000 | **198,500** |

## The check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

## Claude's answer to the check

- **Files used:** the figures come only from `copperleaf/customers.csv`, copied unchanged to Claude's computer to be added up. Earlier in this conversation Claude also read the Step 13 instructions, which include an answer key, so Claude's agreement with that key is not an independent check.
- **Sources:** the 30 limits are the `credit_limit` column; the subtotals and total were computed from them by code; the count of 30 is the number of customer rows.
- **Guesses:** none. The amounts have no currency symbol in the file.
- **Files changed:** none in `copperleaf/`. The only new item in the repository is this file, in the new `work/briefs/` folder.

This is the AI checking its own work. The person's check is logged in `work/my-checks.md`.
