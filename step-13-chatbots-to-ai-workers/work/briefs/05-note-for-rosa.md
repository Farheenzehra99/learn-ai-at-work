# Note to Rosa (draft)

**Date:** Monday 2 November 2026

Rosa, here is what four checks on the receivables files found.

- **Credit limits:** the limits of all 30 credit customers total **198,500**. (`01-credit-limit-total.md`)
- **Overdue:** **8 customers** have overdue invoices, totalling **17,765.64**, not counting the disputed one. Brickyard Bistro's INV-4199 (1,084.06) is disputed, so it is not for chasing. Riverside Deli shows 495.46 overdue, but please note that a payment of 495.46 (PAY-9037) is still held until Ben confirms what it pays. (`02-overdue.md`, `02-overdue.xlsx`)
- **Due 2 to 6 November:** **869.02** in two invoices: Bluebell Tea House, INV-4247, 50.50 on 4 November, and Corner Cup Coffee Co., INV-4251, 818.52 on 6 November. (`03-due-this-week.md`)
- **Westgate remittance:** PAY-9038 (**2,838.61**) pays INV-4197 (1,395.69) and INV-4256 (1,442.92), and the amounts add up exactly. (`04-westgate-remittance.md`)

**One thing to know:** the step 04 `figures.csv` still shows payments you approved as unapplied. The overdue and due-this-week figures use a corrected copy, `figures-corrected.csv`; the step 04 file has not been changed. (`02-overdue.md`)

---

## Record (not part of the note)

The brief:

```text
Write a half-page note to Rosa on what the four briefs above found, citing each file. Save it as step-13-chatbots-to-ai-workers/work/briefs/05-note-for-rosa.md.
```

The check prompt:

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

Claude's answer:

- **Files used:** the results of briefs 1 to 4, as saved in this folder. The note's date (2 November 2026) is from the Step 13 facts, not from a brief result. The PAY-9037 hold comes from `rosas-decisions.md`, by way of `02-overdue.md`.
- **Sources:** each bullet of the note names the brief file its figures come from. The closing paragraph rests on `02-overdue.md`.
- **Guesses:** no figures. "Not for chasing" rests on policy 6.2, which the note does not cite.
- **Files changed:** only this file was added. The note is a draft and has not been sent.

This is the AI checking its own work. The person's check is logged in `work/my-checks.md`.
