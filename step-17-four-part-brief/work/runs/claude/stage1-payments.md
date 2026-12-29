# Run — Claude, staged (instruction 5)

**Brief:** `../../brief.md` · **As-of:** Monday 2 November 2026  
**Prompt used:** Run brief, **stage 1 only**, save in `runs/claude/`, then stop.

## Stage 1 — payments matched

**Source:** `payments-week-44.csv` · **Count:** 42 rows · **Total:** **31,367.91**  
**Matched exact:** 34 · **Needs a person:** 8

| payment_id | result | reason (short) | policy |
| --- | --- | --- | --- |
| PAY-9035 | needs a person | Part 50.49 of 100.99 open INV-4247 | §8 |
| PAY-9036 | needs a person | Overpays INV-4242 by 120.00 | §8 |
| PAY-9037 | needs a person | No ref; amount = INV-4220 — **confirm phone, no guess** | §8.1 |
| PAY-9038 | needs a person | One pay → INV-4256+INV-4197; remittance confirms | §8 |
| PAY-9039 | needs a person | Duplicate INV-4215 / PAY-9001 | §8 |
| PAY-9040 | needs a person | INV-4122 already paid | §8 |
| PAY-9041 | needs a person | Payer not a customer (KESTREL) | §8 |
| PAY-9042 | needs a person | INV-9999 does not exist | §8 |
| *34 exact rows* | matched | payer + ref + open amount | §8 |

**Person list ready → STOP (stage 1).** No apply executed.

### Check vs step 1 (learner)

- 42 rows ✓ · total 31,367.91 ✓ · 34/8 split ✓ · 8 reasons match step-01 summary ✓  

**Stage 1: PASS** → released `Go on to stages 2 and 3.`