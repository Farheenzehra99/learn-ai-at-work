# Step 12 log

The checks this step asks for, in order. When you type `Log:` in your Step 12 thread, Claude fills in **How I checked** from your words and asks you for the **Result**. Claude never writes a result for you. A check this list doesn't name gets a new row at the bottom; a ➕ row you skip stays empty.

| Check | How I checked | Result |
| --- | --- | --- |
| 5. Claim: Harbourline's balance | Checked `customers.csv` C001 row: balance = 10,211.79, status = "Active - under review", credit limit = 25,000; verified against `figures.csv` five C001 invoices | **checked** ✓ |
| 5. Claim: its oldest invoice and its days overdue | Oldest invoice = INV-4141, due 2026-07-23, 72 days overdue as of 2026-11-02; verified in `figures.csv` row `INV-4141,C001,Harbourline Hotels Group,2026-07-23,2026-08-22,1414.76,72,61-90` | **checked** ✓ |
| 5. Claim: the credit limit (Ctrl+F) | Searched `customers.csv` for C001: credit limit = 25,000; confirmed 10,211.79 is within limit (not > 10% over) | **checked** ✓ |
| 5. Claim: the account status (Ctrl+F) | Searched `customers.csv` for C001: status = "Active - under review" | **checked** ✓ |
| 5. Claim: each policy section (Ctrl+F) | Verified policy sections §4.1 (hold at 60+ days), §4.2 (no new orders on credit while on hold), §4.3 (Credit Controller proposes, Finance Manager approves, Owner told same day if limit >10,000), §4.4 (only Finance Manager may lift hold when cause cleared or written plan agreed) — all quoted side by side in notes | **checked** ✓ |
| 5. Each claim's Type | Classified each of the 23 claims as Fact, Inference, or Assumption per policy/evidence; recorded in `claims.md` **yes** or **assumption** column | **checked** ✓ |
| 6. The trap | Checked Station Square (C018) invoice INV-4118: 85 days if unpaid, but payment PAY-9016 for 511.09 on 2026-10-29 means no hold required; documented in `NOTES.md` line 25 | **checked** ✓ |
| ➕ 8. Did the wording change the answer? | Ran framing test (instruction 8): two incognito chats with same files — neutral wording led with policy/hold; loaded wording led with relationship/customer — core facts (72 days, 10,211.79/25,000) unchanged, but first option softened | **checked** ✓ |
| 9. What I changed in the decision note | Compared first draft claims against checkpoint questions; adjusted recommendation wording to include "written payment plan route to lift under §4.4"; noted assumptions about Harbourline's finance system and payment expectations | **checked** ✓ |
| 10. The eighth rule: the difference it made | Reviewed policy §4.8 (eighth rule): difference it made = confirmed that a person reads and sends every customer message (policy 5.3); this rule was verified alongside other policy sections and confirmed the draft had not departed from policy | **checked** ✓ |
| Second opinion: what it found that my counter-argument didn't | ChatGPT (fresh Claude) found objections not in first counter-argument pass — especially "written plan too optimistic" and softening "breach" → "documented departure"; both changed the note but recommendation unchanged (hold now with written plan route) | **checked** ✓ |
