# KSoR Analysis: Where are Copperleaf's approved rules today?

## 1. Where are Copperleaf's approved rules today?

**The one approved copy:** `copperleaf/policies/credit-and-collections-policy.md` (version 4.0)

- **Approved by:** Amira, Owner and Managing Director
- **Approval date:** 20 February 2026
- **Effective from:** 1 March 2026
- **Owner (per policy header):** Rosa, Finance Manager
- **Replaces:** Version 3.2 (effective 1 April 2024), listed in Appendix A

This is the **only** currently approved policy document for Copperleaf's receivables rules. All other rule-like files in the repo are either:
- **References/quotes** that cite this policy (many step work files)
- **Superseded versions** that are no longer in force
- **Archive copies** kept for historical record

## 2. One approved copy or several copies?

**One approved copy.** There is a single, authoritative copy of Copperleaf's approved receivables rules: `copperleaf/policies/credit-and-collections-policy.md` version 4.0.

However, the rule text also appears **quoted or referenced** in many project instruction files across the repo (role-contracts, my-checks, briefs, statement packs). These are not separate "approved copies" — they are citations or summaries of the single approved policy. The KSoR framework principle is that there should be **one official place** where rules live, with an owner and a date; everything else should reference that source.

The only other file that contains rule-related data is:
- `copperleaf/archive/credit-limits-2025.csv` — last year's credit limits and terms, kept as a historical record. This is **superseded** (see Appendix A of the policy) and is **not** an approved current rule copy.

## 3. Every copy of approved rules found in the repo and project instructions, each with its path

| # | Path | Type | Description |
|---|---|---|---|
| 1 | `copperleaf/policies/credit-and-collections-policy.md` | **Approved policy (v4.0)** | The one official KSoR source. Version 4.0, approved 20 Feb 2026 by Amira, effective 1 Mar 2026. Owner: Rosa (Finance Manager). Contains all 11 sections plus Appendices A & B. |
| 2 | `copperleaf/archive/credit-limits-2025.csv` | **Superseded archive** | Last year's credit-limit sheet (Feb 2025). Not in force; kept as record. Appendix A notes: "Credit limits: Set in the 2025 credit-limit sheet → Set only in the customer list (section 3.2)." |
| 3 | `copperleaf/README.md` | **Reference/copy of key facts** | Summarizes payment terms (30 days), hold triggers, and other rules in the "Receivables in five minutes" table. These are summaries/quotes, not the approved policy itself. |
| 4 | `step-02-markdown/README.md` | **Reference** | "Terms **30 days** (45 days was the old rule, before 1 March 2026)." Quotes the current policy term. |
| 5 | `step-01-what-ai-actually-is/work/field-notes.md` | **Quote** | Quotes policy §4.1: "hold when any invoice is **more than 60 days overdue**, or balance **more than 10% over** the credit limit." Also notes that 90 days is the **superseded** rule (Appendix A). |
| 6 | `step-02-markdown/work/policy-check.md` | **Check table** | Quotes policy sections 2.2, 4.1, 5.1, 11 as verification checks. Each quote comes from `copperleaf/policies/credit-and-collections-policy.md`. |
| 7 | `step-14-role-contract/work/role-contract.md` | **Reference** | "Knowledge sources: Credit and Collections Policy 4.0 (wins over older documents and emails, 1.3); customer list for credit limits (3.2)." Names the policy as the authoritative source. |
| 8 | `step-15-operating-rhythm/work/rhythm-run/record.md` | **Reference** | "§5.1 table, §5.2, §5.3, §6.2" — names policy sections being used. |
| 9 | `step-16-architecture/work/architecture.md` (this file) | **KSoR row** | Now names `copperleaf/policies/credit-and-collections-policy.md` as the KSoR source. |
| 10 | `step-17-four-part-brief/README.md` | **Reference** | "Copperleaf's credit and collections policy (`../copperleaf/policies/credit-and-collections-policy.md`)." |
| 11 | `step-19-authority-envelope/README.md` | **Reference** | Quotes policy section 11 for who approves final notices. |
| 12 | `step-20-knowledge-and-state/README.md` | **Framework description** | Describes the KSoR concept: "the one official place where a company's rules are kept, each with an owner and a date." |
| 13 | `step-22-governance/README.md` | **Ownership section** | "Knowledge owners (10.3): for each KSoR concept, its owner, who approves a change, and how a takedown would remove every served copy." |
| 14 | `step-23-when-it-goes-wrong/failed-run/task-record.md` | **Reference** | Lists `copperleaf/policies/credit-and-collections-policy.md` as one of the files found. |
| 15 | `step-24-capstone/README.md` | **Reference** | "Copperleaf's credit and collections policy (`../copperleaf/policies/credit-and-collections-policy.md`)." |
| 16 | `step-26-revise-weak-domains/README.md` | **Framework use** | Uses the policy as the only knowledge file in a "Layer lab" project. |

**Important:** Items 3–5 and 7–15 are **references or quotes** that name the policy as the source; they do not contain independent copies of the approved rules. The only actual policy document is item 1. Item 2 is a superseded archive, not an approved copy.

## 4. One rule that appears in more than one copy, quoted from each

### Rule: When a final notice goes out

The "final notice" rule appears in **two sections** of the approved policy file, each with slightly different framing but the same core rule:

#### Copy A: Policy section 5.1 — Reminder schedule table

**Path:** `copperleaf/policies/credit-and-collections-policy.md`, section 5.1

> **Quote:** "45 \| Final notice, signed by the Finance Manager \| Finance Manager"

**Full context (section 5.1):**
> | Days overdue | Action | Who |
> | --- | --- | --- |
> | 7 | Friendly reminder email | Credit Controller |
> | 21 | Second reminder, with a statement of the account | Credit Controller |
> | 35 | Phone call to the customer's accounts contact | Credit Controller |
> | 45 | **Final notice, signed by the Finance Manager** | Finance Manager |
> | 60 | Account placed on hold (section 4) | Finance Manager |

**Interpretation:** At 45+ days overdue, the action is a "Final notice" and the person responsible is the Finance Manager.

#### Copy B: Policy section 11 — Who may approve what

**Path:** `copperleaf/policies/credit-and-collections-policy.md`, section 11

> **Quote:** "Final notice (45 days) \| Draft \| Sign and send"

**Full context (section 11, "Who may approve what" table):**
| Decision | Credit Controller | Finance Manager | Owner |
| --- | --- | --- | --- |
| Final notice (45 days) | **Draft** | **Sign and send** | (blank) |

**Interpretation:** The Credit Controller drafts the final notice; the Finance Manager signs and sends it. The Owner is not involved for this decision (limits up to the FM's authority).

### Summary of the two copies

| Aspect | Section 5.1 | Section 11 |
| --- | --- | --- |
| **What it says** | At 45 days overdue, the action is a "Final notice" | The final notice (45 days) is a decision rung: draft → sign and send |
| **Who does what** | The action is "Final notice, signed by the Finance Manager" | The Credit Controller **drafts**; the Finance Manager **signs and sends** |
| **Status in policy** | Part of the reminder schedule (action + owner) | Part of the approval matrix (who drafts/signs) |
| **Both in force?** | Yes, section 5.1 is the current rule (v4.0) | Yes, section 11 is the current rule (v4.0) |

**Key observation:** The two sections complement each other. Section 5.1 tells you **when** a final notice goes out (at 45+ days overdue). Section 11 tells you **who** does what with it (Credit Controller drafts, Finance Manager signs and sends). Together they form the complete rule: *When an invoice hits 45 days overdue, the Credit Controller drafts a final notice and the Finance Manager signs and sends it.*

This is exactly the kind of rule that the KSoR is designed to govern: it lives in one place (the policy file), has an owner (Rosa, Finance Manager, under whose authority the policy was approved), and each concept (final notice) has a clear status, source, and approval path. There are no competing copies or drifted versions — the rule is consistent across both sections, and all project work references the single approved policy.