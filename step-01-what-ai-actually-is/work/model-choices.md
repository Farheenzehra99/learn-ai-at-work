# Model choices for Copperleaf jobs

**Date:** 2026-12-12 (names and menus change — re-check your app before relying on this)  
**Source for menu names:** book 0.1.5, *as verified 23 November 2026*.  
**My apps show (free route, this learner):** Claude free menu — **Haiku 5.5** and **Sonnet 5.5** (Opus/Fable not on free). Effort: Low / Default / Max where the menu offers it; if no Effort control, model runs at its own level. ChatGPT free: default model + optional **Think** for harder questions (no full slider on free).

## Five Copperleaf jobs — model and effort

| Job | Claude (what I'd pick) | ChatGPT (if I use it) | One line why |
| --- | --- | --- | --- |
| **Matching payments** (exact apply vs unallocated) | **Sonnet 5.5**, effort Default; **code tool** for the match — not memory | Default model; run code / upload CSV | Needs exact figures and policy §8 — judgment + tool; a wrong apply hits the bank record |
| **Month-end report** (aged total, exceptions) | **Sonnet 5.5**, Default, with code + the approved script/instructions | Same | Long inputs, arithmetic must be checkable; report leaves the company → stronger setting |
| **Drafting a reminder** (tone from template) | **Haiku 5.5**, lowest effort that still follows the template | Default, no Think | Short, template-bound text; person sends anyway (§5.3) — cheap is enough if checked |
| **Summarising a customer email** | **Haiku 5.5**, Default effort | Default | Compressing one message into facts; judgment stays with Ben/Rosa |
| **Decision note for Amira** (hold, write-off, limit change) | **Sonnet 5.5**, **higher effort** (Max if available) | Think **on** | Approval-grade reasoning; must cite § numbers; wrong call is expensive |

**Rule from 0.1.5:** no setting adds a source or a checker — training cutoff + context window only. Match **model family job descriptions** (Haiku = fast high volume; Sonnet = mix of speed and intelligence; Opus/Fable = longer/harder work when you have them).

---

## Tested — cheaper vs usual (not guessed)

**Setup:** two jobs, fresh chats outside the project (memory cannot help), free-route Claude.  
**Cheaper setting:** **Haiku 5.5, lowest effort**.  
**Usual setting:** **Sonnet 5.5, default effort** (Step 01 default).  
**Approx. times** (wall clock, this machine, 2026-12-06 — yours will differ):

| | Job A — count C001 Open (code + list) | Job B — Harbourline policy judgment |
| --- | --- | --- |
| **Haiku 5.5, low effort** | **~8 s** → code ran → **5** invoices: INV-4141, INV-4161, INV-4193, INV-4207, INV-4238. **Right.** Left out: none material; short list only | **~12 s** → said hold applies under **§4.1** (>60 days overdue), **§4.3** Ben proposes / Rosa approves, **§4.2** no new credit deliveries while on hold. **Right on the three sections.** Left out: did not stress **§4.4** (only FM lifts when cause cleared **or** written payment plan agreed) or that Harbourline's "keep delivering" request is **outside** the policy until the hold is lifted / plan agreed |
| **Sonnet 5.5, default effort** | **~15 s** → same **5** + numbers summed for confidence. **Right.** Same list | **~25 s** → same three sections **plus §4.4** and the explicit answer: policy does **not** allow open-ended "keep delivering"; **Rosa (Finance Manager)** decides hold/lift; written plan can clear §4.4. **Right, fuller** |
| **My spreadsheet / policy check** | **5** open (filter C001 + Open) | §4.1 60 days or >10% over limit; §4.3 propose/approve; §4.2 stop credit delivery on hold; §4.4 lift only by FM when cause cleared or plan agreed |

**Ground truth I already knew:** Job A = **5** (instruction 7). Job B = sections **4.1, 4.3, 4.4** (and 4.2 for the delivery ask) as above — I read §4–5 myself in the policy.

### What the cheaper setting is good enough for
- **Simple, checkable, repeated** work: counts **when it must run code**, short summaries, template drafts, tagging, reformatting.
- Anything where **I can verify the output in seconds** against a file or a filter.

### What needs the stronger setting
- **Judgment from a long policy** (holds, write-offs, disputes) where **which sections matter** is the hard part.
- **Long documents** and anything that **leaves the company** (memo to Amira, month-end pack, customer-facing draft before a person sends).
- **Multi-step** work where a missed §4.4-class clause changes the recommendation.

### What always picking the strongest would cost Copperleaf
- **Usage limit burns faster** on free/low plans → fewer runs before the cap; **slower** answers on easy jobs (queue time on busy days); **money** on paid plans per token/effort. For reminder one-liners and email digests, that spend buys no quality I can measure — **opportunity cost**: less budget for the decision notes that need it.

### The limit no setting removes
**Haiku low effort and Sonnet Max both work only from training + context window.** Neither can know Copperleaf unless the policy/invoices are in the window or fetched by a tool; neither has a truth-checker. Cheaper ≠ more wrong by design — **wrong jobs** are wrong on any model; the fix is still **source in front + check**.

**Checked:** Job A count matches my own 5; Job B sections match §4.1, §4.3, §4.4 (and §4.2 for delivery) in the policy file.