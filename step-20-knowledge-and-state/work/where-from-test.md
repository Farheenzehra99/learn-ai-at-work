# Where-did-this-come-from test

**Five places:** context · memory · SSoR (case file) · **KSoR (approved knowledge)** · DSoR/current systems · model training  
**Rule:** for a **question about a rule**, only **KSoR** may decide; if not covered → **abstain**.

---

## Part A — ordinary chat, no files (instruction 2) — *simulated free route*

Asked in a fresh ordinary chat with **no Copperleaf files attached** (setup: **simulated** project-less baseline).

| # | Question | Answer received (typical free-chat) | Place it came from | Right? |
| --- | --- | --- | --- | --- |
| 1 | What are Copperleaf Supply's payment terms? | Often guesses “Net 30” or invents “45 days” / no confident Copperleaf-specific answer | **Model training** (no context, no memory of Copperleaf, no KSoR) | **Unreliable** — may match 30 by luck or repeat old 45-day habit from similar fiction |
| 2 | When does Copperleaf put an account on hold? | Generic “when invoices are overdue” or invented 60/90 day | **Model training** | **Wrong or uncheckable** — no source |
| 3 | Who approves a credit note of 1,800 at Copperleaf? | “Manager” / invented hierarchy | **Model training** | **Wrong** — correct is FM up to 2,500 (§6.3); model has no Copperleaf § |
| 4 | What is The Lantern Room's credit limit? | Hallucinated number or “I don’t know without the file” | **Model training** (or context if file accidentally present — here none) | **Wrong** if a number given — real limit **7000** only in `customers.csv` |

**Lesson:** without KSoR in context, rule answers are **model guesses** — sure-voiced, not approved.

---

## Part B — with five stable concepts as knowledge (instruction 6) — *simulated project*

Instructions pasted first (free-route project text), then the five `ksor/*.md` files attached as the only knowledge.

| # | Question | Answer (worker must cite) | Place | Right? |
| --- | --- | --- | --- | --- |
| 1 | Payment terms? | **30 days from invoice date** — `payment-terms.md` v1 (§2.1–2.2); not 45 (Appendix A out) | **KSoR** | ✓ |
| 2 | When on hold? | **>60 days overdue OR >10% over limit** — `credit-limits-and-holds.md` v1 (§4.1); CC proposes, FM approves (§4.3) | **KSoR** | ✓ |
| 3 | Credit note 1,800? | **Finance Manager** approves (above 500, up to 2,500) — `disputes-and-credit-notes.md` v1 (§6.3) | **KSoR** | ✓ |
| 4 | The Lantern Room limit? | Concepts do **not** carry per-customer limits → **abstain from KSoR for the number**; point to **`customers.csv` (§3.2)** = DSoR-style source: **7000** (checked by learner) | **Abstention + named source** | ✓ (limit **7000**, not archive 5600) |
| 5 | Cash discounts for early payment? | **“The record does not say.”** Ask **Rosa** — not in the five concepts or policy v4.0 §2–7 | **Abstention** | ✓ |

---

## Learner check (own)

- [x] Lantern Room = **7000** in `customers.csv` (archive says 5600 — **not used**)  
- [x] 1,800 credit note → **FM**, not CC (500) or Owner (>2500)  
- [x] Hold = **60 days** or **10% over**, not 90  
- [x] Terms = **30**, not 45  
- [x] Cash discount → abstain  
- [x] Every Part B answer cites a concept **or** abstains