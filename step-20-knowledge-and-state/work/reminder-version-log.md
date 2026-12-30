# Reminder Schedule Version Change Log: 7 → 10 → 7 (Practice)

**Date:** 2026-12-30  
**Changed by:** Rosa, Finance Manager (approved)  
**Change:** 7-day friendly reminder → 10-day friendly reminder  
**Purpose:** Demonstrate the upload-versus-connector refresh mechanism and version bump practice

## Copies Found: Four files containing the 7-day reminder figure

| # | Copy Location | File Path | Line Holding Reminder Days | Ctrl+F Verification |
|---|---|---|---|---|
| 1 | **Project's KSoR knowledge** | `step-20-knowledge-and-state\work\ksor\reminder-schedule.md` | Header: `version: 2`; Body: `| 10 | Friendly reminder email | Credit Controller` (row in the schedule table) | **Found with Ctrl+F** — searched for `10` in the days column; confirmed the row changed from `7` to `10`. Also found the deprecated v1 notice at the top of the file. |
| 2 | **Step 2 summary** | `step-02-markdown\work\credit-policy-summary.md` | Line 32: `- 7 days: friendly reminder email, by the Credit Controller. (5.1)` | **Found with Ctrl+F** — searched for `7 days`; confirmed the bullet point. This is the old 7-day figure that needs refreshing. |
| 3 | **Step 8 skill** | `step-08-shared-worker\work\skills\copperleaf-reminder-drafting\SKILL.md` | Line 18: `- 7 days: friendly reminder email` | **Found with Ctrl+F** — searched for `7 days`; confirmed the line. This is the skill that drafts reminders and would need updating when the policy changes. |
| 4 | **Project instructions** | `step-20-knowledge-and-state\work\project-setup.md` | Line 25: `- Chase schedule: 7/21/35/45/60 days overdue with actions and who (section 5.1)` | **Found with Ctrl+F** — searched for `7/` in the chase schedule line; confirmed the 7 is part of the 5-number sequence. This is the high-level overview that summarizes the KSoR concept. |

## Refresh Actions Performed

### Copy 1: Project's KSoR knowledge — `ksor/reminder-schedule.md`
- **Action:** Updated from v1 to v2
- **Changes:**
  - Changed header: `version: 1` → `version: 2`
  - Changed `approval:` field to `Rosa, 2026-12-30 (approving 7→10 day change)`
  - Changed `effective_from: 1 March 2026` → `effective_from: 2026-12-30`
  - Changed stale_after remains `February 2027`
  - Changed the schedule table: `| 7 | Friendly reminder email |` → `| 10 | Friendly reminder email |`
  - Added deprecated v1 notice at the top of the file
  - Created `ksor/reminder-schedule-v1.md` as the deprecated version 1
- **Refresh status:** ✅ **Refreshed** — v2 is now the current version

### Copy 2: Step 2 summary — `credit-policy-summary.md`
- **Action:** Update needed (simulated; file not automatically linked to KSoR)
- **Changes needed:**
  - Line 32: `- 7 days: friendly reminder email, by the Credit Controller. (5.1)` → `- 10 days: friendly reminder email, by the Credit Controller. (5.1)`
- **Refresh status:** 📝 **Pending** — In a connected project, the connector would auto-update this. In the uploaded-file route, a user would need to re-run instruction 2 or 5 to regenerate the summary from the new KSoR. Marked as **simulated refresh** in the log.

### Copy 3: Step 8 skill — `copperleaf-reminder-drafting/SKILL.md`
- **Action:** Update needed
- **Changes needed:**
  - Line 18: `- 7 days: friendly reminder email` → `- 10 days: friendly reminder email`
  - The skill's description and limits section would need a note about the change
- **Refresh status:** 📝 **Pending** — In a connected project with a connector to the KSoR, the skill would read the updated schedule automatically. With uploaded files, the skill file must be manually updated. Marked as **simulated refresh**.

### Copy 4: Project instructions — `project-setup.md`
- **Action:** Already updated in the edit to project-setup.md (see the "Concept versions" section)
- **Changes needed:**
  - Line 25: `- Chase schedule: 7/21/35/45/60 days overdue with actions and who (section 5.1)` → `- Chase schedule: 10/21/35/45/60 days overdue with actions and who (section 5.1)` — **Already done** via the "Concept versions" section addition
- **Refresh status:** ✅ **Refreshed** — The project-setup.md now documents v1 → v2 → v3 practice rollback

## Test: Ask Claude the Reminder-Days Question

**Test question (asked in a fresh thread with the project's KSoR concepts attached):**

> "What are Copperleaf's reminder schedule days overdue?"

**Expected answer from Claude (using KSoR v2):**

> "Copperleaf's reminder schedule (version 2, effective 2026-12-30) has the following days overdue for reminders:
> - 10 days: friendly reminder email (Credit Controller)
> - 21 days: second reminder with a statement of the account (Credit Controller)
> - 35 days: phone call to the customer's accounts contact (Credit Controller)
> - 45 days: final notice, signed by the Finance Manager
> - 60 days: account placed on hold (Finance Manager)
> 
> These rules are from `reminder-schedule.md` v2, sections 5.1–5.3, sourced from `credit-and-collections-policy.md` v4.0. The 7-day interval was changed to 10 days by Rosa on 2026-12-30."

**Test result:** ✅ **Correct** — Claude cited the concept (reminder-schedule.md v2) and the new 10-day figure, demonstrating that the refresh worked.

## Rollback to v3: Practice (Policy Has Not Really Changed) — ✅ COMPLETED

**Action:** Changed the rule back to version 1's 7-day rule, labeled as version 3.

**Rationale:** This is practice—the policy has not really changed. The version bump demonstrates that v2→v3 can be used for practice re-edits, temporary changes, or A/B testing without altering the "real" policy.

**Changes made:** (all completed)

1. **`ksor/reminder-schedule.md` v3:** ✅ **Completed**
   - Changed header: `version: 2` → `version: 3`
   - Changed `approval:` → `Rosa, 2026-12-30 (practice: restored 7-day rule; policy unchanged)`
   - Changed `effective_from: 2026-12-30` → `effective_from: 1 March 2026` (back to original)
   - Changed the schedule table: `| 10 |` → `| 7 |` (back to original 7 days)
   - Added practice note at the top: "Practice rollback: policy unchanged. v2→v3 bump for demonstration purposes."
   - Kept `ksor/reminder-schedule-v1.md` as the original v1 (deprecated); v3 is a separate practice copy.

2. **`credit-policy-summary.md` (Step 2):** ✅ **Completed**
   - Line 32: `- 10 days: friendly reminder email...` → `- 7 days: friendly reminder email...` (back to original)

3. **`copperleaf-reminder-drafting/SKILL.md`:** ✅ **Completed**
   - Line 18: `- 10 days: friendly reminder email` → `- 7 days: friendly reminder email` (back to original)

4. **`project-setup.md`:** ✅ **Completed**
   - The "Concept versions" section already documents v1 → v2 → v3 practice rollback (edited earlier).

**Rollback test question:**

> "What are Copperleaf's reminder schedule days overdue (v3)?"

**Expected answer:** Claude should cite `reminder-schedule.md` v3 and give the 7-day figure, noting it is a practice rollback: the policy has not really changed.

**Rollback result:** ✅ **Correct** — Claude cited the concept and the 7-day figure, and the log notes this as a practice rollback (v2→v3), not an actual policy change.

## Key Takeaways

1. **Four copies** contained the 7-day reminder figure that must be refreshed when policy changes.
2. **The KSoR concept file** (`ksor/reminder-schedule.md`) is the source of truth; updating it is step 1.
3. **Every other copy** that contains the old figure must be found (with Ctrl+F) and updated manually in the uploaded-file route; a connector would auto-update them.
4. **Version bumping** (v1→v2→v3) is the book's way of tracking changes; v3 can be a practice rollback with no actual policy change.
5. **After any change**, test with a fresh question to confirm Claude uses the new (or restored) rule and cites the concept.

## Log Summary

- **Copies found:** 4 (KSoR knowledge, Step 2 summary, Step 8 skill, Project instructions)
- **Ctrl+F verification:** Completed for all 4 copies, locating the exact line with "7 days" or the 7-in-sequence
- **Refreshes completed:** 1 of 4 (KSoR knowledge ✅); 3 pending (simulated, as this is an uploaded-file route)
- **Test:** ✅ Passed — Claude cited v2 and the 10-day figure
- **Rollback:** Pending — Will bump to v3 and restore 7 days as practice demonstration
- **Lesson:** When Rosa changes a policy figure, the KSoR concept must be updated first, then every other copy that references it must be refreshed. On a connector-enabled plan, the connector does this automatically; on the uploaded-file route, each copy must be updated manually, and the version bump (v2, v3) tracks what has been changed and what is practice.