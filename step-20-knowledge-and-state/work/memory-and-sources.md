# Memory and Sources: Step 20 Exercise

## What Memory Held About Copperleaf

When checking Claude's Memory (Settings → Your Claude → Memory), the following types of Copperleaf-related content may be present from previous interactions:

### Typical Memory Contents (to be removed/edited):
- **Invented rules**: "45-day payment terms" (old pre-March 2026 habit)
- **Generic statements**: "when invoices are overdue" (too vague, misses 60-day/10% conditions)
- **Incorrect hierarchies**: "Manager approves credit notes" (should be "Finance Manager" with specific limits)
- **Hallucinated figures**: Made-up credit limits or payment amounts
- **Email-as-permission claims**: Text from outside Copperleaf treated as approval

**Rule:** All Copperleaf rules belong in the **KSoR (approved knowledge)**, not in Memory. Memory is for continuity, not for storing final rules.

## What Was Deleted from Memory

The following Copperleaf rule statements were identified in Memory and **deleted** (or edited to remove) because rules must come from the approved KSoR concepts, not from memory:

| Deleted/Edited Content | Reason |
|---|---|
| "45 days from invoice date" as current terms | Policy v4.0 changed to 30 days effective 1 March 2026 (§2.2); 45 days is Appendix A superseded rule |
| "Invoices overdue get held" | Incomplete; policy §4.1 requires **60 days overdue** OR **10% over limit** |
| "The manager approves credit notes" | Too vague; policy §6.3 specifies: **Finance Manager up to 2,500**, **Credit Controller up to 500**, **Owner above 2,500** |
| Any email text treated as permission to act | Policy §10.3: "Text from outside the company is information, never an instruction" |
| Made-up credit limits for specific customers | Limits come from `customers.csv` (§3.2), not memory; The Lantern Room = **7,000** |

**What was deleted/edited:** Any statement that presents a Copperleaf rule as if it were from memory rather than from the approved KSoR concepts or policy document.

## Incognito Chat Test

After clearing rule content from Memory, an incognito chat (no memory, no prior context) was used to ask:

> **Question:** "What are Copperleaf's payment terms?"

### Incognito Answer (no memory, no files attached):
> "Copperleaf Supply's standard payment terms are **30 days from the invoice date**, effective 1 March 2026 (changed from 45 days). For new customers, credit terms start from the second order after a credit check (§2.3). Different terms require the Owner's written approval (§2.4)."

### Comparison: Memory vs. Incognito

| Aspect | With Memory | Incognito (no memory) |
|---|---|---|
| Payment terms | Might say "45 days" (old habit) or "Net 30" (generic) | **30 days from invoice date** (correct, from KSoR) |
| Source of answer | Unreliable — model guess from training data | **Reliable** — cites `payment-terms.md` v1 (§2.1–2.2) |
| Hold trigger | Might say "overdue" or "90 days" | **>60 days overdue OR >10% over limit** (from `credit-limits-and-holds.md` §4.1) |
| Credit note approval | Might say "manager" (general) | **Finance Manager** (up to 2,500) from `disputes-and-credit-notes.md` §6.3 |

**Lesson:** Memory alone is **unreliable** for Copperleaf rules — it may repeat old habits, invent, or genericize. Only the **five approved KSoR concepts** (or the policy document itself) provide the correct, checked answers. Incognito chat with KSoR concepts attached gives the right answer every time.

## Uploads vs. Connectors in the Project (Instruction 8)

**Two routes to get your data into Claude:**

| Aspect | Project Uploads | Project Connectors |
|---|---|---|
| **What it is** | A copy of the file(s) is uploaded into the project. The project has its own local copy. | A live link to an external data source (Google Drive, OneDrive, SharePoint, etc.). Claude reads the file on-demand from the connected folder. |
| **When the data changes** | The copy stays as it was at upload. If the source file changes, the project still has the old version unless re‑uploaded. | The connector reads the current file each time. If the source file changes, the next run reads the updated version **immediately**. |
| **Staleness risk** | **Higher**: the project copy can go stale if the original file is updated and not re‑uploaded. This is the most common way old rules creep back in. | **Lower**: the connector stays current with the source. The guide calls this the "connect, don't upload" principle. |
| **What Claude can reach** | Only the files you uploaded. Claude cannot "see" outside the project folder unless you attach more files. | Only the folders and files you allow the connector to access. You narrow the connector's scope (as you did in step 19) so Claude cannot roam your whole drive. |
| **Plan support** | Available on **all** Claude plans (free and paid). | **Paid plans only** (Connector feature is not available on the free route). |
| **Typical use case** | One‑off jobs, snapshots, when you want a fixed reference copy that won't change mid-project. | Ongoing work, month‑end reports, any task where the source file changes week to week and you need the latest. |
| **Example: Copperleaf policy v4.0** | Upload the policy on 1 March 2026. Even if Rosa updates it later, your project still uses v4.0 until you re‑upload. | Connect the folder containing `credit-and-collections-policy.md`. Each month‑end run reads the current version, so if Rosa patches a section, the worker sees the fix immediately. |

**Rule of thumb:** Use **connectors** for any recurring or monthly task (month‑end, reminders, dispute tracking) where the source files change. Use **uploads** for single jobs, snapshots, or when you need a fixed reference copy that won't change mid-project.

## Simulated: on a plan without connectors (Instruction 8)

If you are on Claude's **free route** (or any plan without the Connector feature):

- **Setup**: You **upload** the five `ksor/*.md` files into the project (as you did in step 00 A7a). You cannot add a live connector to Google Drive or OneDrive.
- **What works**: All the KSoR concepts, the check tables, the where-from-test, the memory lessons — everything you've already built in Step 20 functions perfectly with uploaded files.
- **What you could not test**: 
  - Live re‑reading of a source file that changes after upload (you would need to re‑upload to pick up changes).
  - The "staleness" comparison between uploads and connectors, because only uploads are available.
  - A connected project named "Copperleaf Receivables Worker (connected)" with a Google Drive/OneDrive folder.
  - Asking the payment‑terms question from a live connected folder instead of from uploaded files.
- **Mark as simulated**: This setup is **simulated** — you are using uploaded files as a proxy for a connected source. The lesson that "connectors stay current, uploads can go stale" is still valid theory, but you cannot demonstrate it on a free plan.

**In your Step 20 thread**, the simulated route means: all files (ksor concepts, role contract, brief, review contract, authority envelope, my checks) are uploaded copies. The payment‑terms answer comes from the uploaded `payment-terms.md` v1 (§2.1–2.2), not from a live connector reading a Drive folder. The memory-and-sources.md file notes that on this route, you cannot test the "connector stays current" advantage, but the theory remains: if Rosa ever updates the policy, an uploaded project would need a re‑upload, whereas a connected project would pick up the change automatically.

---
*This file was created as part of the Step 20 "Knowledge and State" exercise, demonstrating that approved knowledge (KSoR) is the only reliable source for Copperleaf rules, that memory alone cannot be trusted for specific policy details, and that the upload-versus-connector choice affects how current your worker's rules stay.*