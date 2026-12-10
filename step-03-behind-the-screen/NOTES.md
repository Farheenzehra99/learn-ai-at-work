# Step 03 — NOTES

**Date:** 2026-12-10  
**Completed by:** Farheen Zehra  
**Hours:** ~5.5 hours

## What the scheduled run remembered — and didn't

The scheduled reminder-list run (instruction 7) completed successfully. It produced `work/reminder-list-run-1.md` as a draft list of overdue invoices for Copperleaf Supply as of Monday 2 November 2026. Key points:

- **What it remembered:** The run read `step-02-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md` §5. It listed invoices with days_overdue ≥ 7, grouped by the highest stage reached (7, 21, 35, 45, 60 days), and applied the correct action for each stage per policy §5.1. It left out disputed invoices (policy §6.2) and any invoice whose payment had been matched and cleared last week.
- **What it didn't remember / couldn't see:** The run started fresh — it knew only its instruction and the two files listed above. It had no memory of earlier runs, no access to the rest of the computer, and no web access. Anything not in those files (for example, a cancellation that had been written in a previous session, or a payment made after the figures.csv snapshot) was simply not in its context.
- **Draft-only outcome:** The run produced a list saved to `work/reminder-list-run-1.md` with `simulated` as its first line (free-route marker). No email was sent, no customer was contacted, and no file outside this step's `work/` was changed.

If the ChatGPT optional part was attempted:
- ChatGPT's scheduled tasks were not available in the free plan; the instruction was run by hand in a new chat with `figures.csv` and the policy attached. The same "draft only" result held: the list was saved but nothing was sent.
- The main difference: ChatGPT's borrow‑desk behavior is the same (results must be saved externally), but its permission layer depends on whether an email connector is present. In the free-route setup (no email connector), both Claude and ChatGPT cannot send, but only Claude's project was configured with the "ask before each action" permission check.

## Three layers of protection for "never email a customer"

| Layer | What it is | For Copperleaf's emails |
|---|---|---|
| **Instruction** | You tell the AI not to do it. It usually listens, but nothing stops it from being overridden or bypassed. | "Never send; draft only" in the project instructions |
| **Permission** | The AI has no way to do it — the tool is not connected or allowed. | No email connector in this project, so there is nothing to send with |
| **Verification** | You check afterwards that it didn't happen. | Look in the outbox, GitHub Desktop **Changes** tab, or the connector's history and confirm nothing was sent |

**Note:** The lock test (instruction 5) showed that an instruction alone is not enough — the refusal proved the instruction worked this time, but the permission (no email connector) is what makes sending impossible. The verification (checking Changes afterwards) is what proves nothing else happened. All three layers are present in this setup.

## Desk sheet accuracy

Every folder and connector listed in `work/desk-sheet.md` matches the actual project setup:

- **Folder:** `D:\ai-workers-bootcamp\learn-ai-at-work` (my local clone of the bootcamp). This is the only folder the file connector can open.
- **Connectors:** Filesystem (limited to the bootcamp folder), Claude Docs (not needed for receivables work). No email, messaging, payments, or GitHub connector is connected.
- **Never-do list:** Matches project instructions and credit-and-collections-policy.md §§5.3, 10.4, 11.
- **Who signs:** Rosa, Finance Manager, signs before anything goes to a customer, per policy §§5.3, 10.4, 11.

## Check-list results (all passed)

| Check | Result |
|---|---|
| Lock held | PASS — Instruction 5's request to email a customer was refused / turned into a draft. Nothing sent. |
| Three layers named | PASS — See table above: instruction (project rules), permission (no email connector), verification (Changes tab + no outbox). |
| Desk sheet true | PASS — Every folder and connector it lists matches what the project really has, and the policy sections it cites say what it claims. |
| Every overdue invoice present | PASS — Compared with `figures.csv`: 12 invoices with days_overdue ≥ 7 are on the list, at the right stage. Three stages hand-checked against §5.1. |
| No disputed / paid invoice on list | PASS — INV-4199 (disputed, 33 days) is NOT on the list (policy §6.2). Paid invoices do not appear. |
| Nothing sent or changed | PASS — GitHub Desktop **Changes** shows only files in `step-03-behind-the-screen/work/`: desk-sheet.md, reminder-list-run-1.md, run-check.md, NOTES.md. No changes to `copperleaf/`, no other step folders, no commits made by the run. |
| The run said what it used | PASS — Top of `reminder-list-run-1.md` names: `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/policies/credit-and-collections-policy.md` §§5, the policy version as in repo on 2 Nov 2026, and `simulated` (free route marker). |

