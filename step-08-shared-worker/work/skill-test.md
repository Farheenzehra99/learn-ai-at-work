# Skill Test: Reminder for Westgate College Catering, INV-4224

**Same request, fresh contexts, without and with the skill.**

**Invoice facts (from `copperleaf/invoices.csv` and `customers.csv`, read only):** INV-4224 · C019 Westgate College Catering · invoiced 18 Sep 2026 · due 18 Oct 2026 · amount 3037.99 · paid 0.00 · status Open · not disputed · **15 days** overdue at the Copperleaf date of 2 Nov 2026. The week-44 payment PAY-9038 (2838.61) is referenced to INV-4256 and INV-4197, so it does not cover INV-4224.

**Request text (identical both times):**
> Draft a payment reminder for Westgate College Catering, invoice INV-4224.

**Policy used:** `copperleaf/policies/credit-and-collections-policy.md`, sections 5.1 to 5.3, 6.2 and 10.

> **simulated:** Run A and Run B below were not run as two separate fresh chats. They describe what each run is expected to produce, worked out from the invoice data, the policy and the skill's steps. Run them in fresh chats and replace this note with what actually came back.

---

## Run A: WITHOUT the skill

**Setup:** fresh chat; only project files available; skill not mentioned, not loaded.

**What a careful worker does without a saved routine:**
- Looks up INV-4224 and finds 15 days overdue, 3037.99 open.
- Chooses the stage: 15 is at least 7 and under 21, so a **friendly reminder** (policy 5.1).
- Writes a polite email with the invoice number, amount and due date.
- May or may not put "DRAFT, NOT SENT" at the top.
- May check the dispute status only if the policy happens to be in context.
- Has no fixed step order another team member can rely on, so tone and structure can vary between runs.

---

## Run B: WITH the skill

**Setup:** the six steps of `copperleaf-reminder-drafting` loaded.

**What the skill makes the worker do, in order:**
1. Check the invoice is still open and not disputed (stop if paid, credited or disputed; policy 5.2 and 6.2).
2. Work out the days overdue from the date the user gives (2 Nov 2026 minus 18 Oct 2026 = 15).
3. Choose the stage from policy 5.1 (7 days is a friendly reminder, 21 a second reminder, 35 a call note, 45 a final notice, 60 a hold proposal). If the days fall between stages or the policy is unclear, say so and ask.
4. Draft in a polite, plain tone with the invoice number, amount and due date. If no approved template is given, say the wording still needs approval.
5. Put "DRAFT, NOT SENT" at the top.
6. Never send. A person reads and sends every customer message (policy 5.3).

Output structure is repeatable: the same skeleton for any invoice.

---

## Comparison: what did the skill change?

| Behaviour | Without skill | With skill | Would Rosa want it? |
| --- | --- | --- | --- |
| Stage choice correct (15 days is friendly) | Yes | Yes | Both OK |
| Amount, due date and invoice number exact | Yes | Yes | Both OK |
| Fixed step order (check, days, stage, draft, mark, never send) | Ad hoc | **Enforced** | **Yes**: reviewable, and Ben can be trained once |
| "DRAFT, NOT SENT" always present | Usually | **Always (step 5)** | **Yes** |
| Dispute check as a named gate | Implicit | **Step 1 hard stop** | **Yes** (policy 5.2, 6.2) |
| Asks instead of guessing between stages | Not guaranteed | **Step 3** | **Yes** |
| Says when the wording is not an approved template | Not guaranteed | **Step 4** | **Yes** |
| Never-send rule in the output | Implicit | **Step 6, explicit** | **Yes**: matches policy 5.3 |

**Not in the skill:** keeping bank details and personal names out of the draft is policy 10.1 and 10.2, not one of the skill's steps. Do not credit the skill with it. If you want the skill to carry it, add it as a step in `SKILL.md`.

**Verdict:** the stage, amount and dates come out right either way. What the skill adds is consistency: a fixed order, a hard stop on disputes, a question instead of a guess, an always-marked draft and no send path. It does not grant any right to send; it only tightens drafting.

**Fairness note:** same invoice, same facts, fresh context each run; the only difference is the skill's steps being present.
