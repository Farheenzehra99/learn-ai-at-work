# Move Test: Moving the Receivables Worker from Claude to the Other Vendor Tomorrow

*If Copperleaf moved the Receivables Worker from this app (Claude/Anthropic) to the other vendor's app (ChatGPT/OpenAI) tomorrow, what would it keep, what would it lose, and what would it have to set up again? This uses the "Rented above, owned below" test from chapter 4.6, and what changes when Ben and Rosa (not only I) use the worker, from chapter 4.10.*

## 1. What would Copperleaf KEEP (because it owns it)?

These are the owned elements that would survive a vendor switch unchanged:

| What it is | Path / Location | Why it stays |
|---|---|---|
| **KSoR: approved knowledge** | `copperleaf/policies/credit-and-collections-policy.md` (version 4.0) | The policy is Copperleaf's own document, approved by Amira on 20 Feb 2026. It lives in Copperleaf's local clone, not in the app. **Keep:** the policy text, its owner (Rosa, FM), its dates, and all concepts (payment terms, credit limits, holds, reminders, disputes, credit notes, write-offs). |
| **KSoR concepts (five rules)** | `step-20-knowledge-and-state/work/ksor/` (to be created in step 20) | Once step 20 creates these, they are Copperleaf's governed concepts with owners, status, and dates. They would be reloaded into whatever app the worker runs in. |
| **Authority Envelope / project instructions** | `step-14-role-contract/work/role-contract.md`<br>`step-16-architecture/work/role-contract.md` | The authority rungs, policy references, and standing rules are the worker's own written rules. They are not tied to Claude's app features. **Keep:** the table of actions with rungs and policy sections, the standing rules (1–9), the escalation and evaluation notes. |
| **DSoR: delegated system rules** | `step-16-architecture/work/role-contract.md` ("What bounds it") | The authority thresholds (observe/recommend/draft/escalate/never) are the worker's own governance. They would transfer as project instructions in the new app. |
| **SSoR: state tracking conventions** | Per-step `work/case-file.md` files (e.g., `step-11-ai-fluency/work/case-file.md`) | The case-file format (trigger, inputs, what the worker may do, who checks, how failure shows) is the worker's own work pattern. It would be recreated in the new app's workspace. |
| **Receivables facts** | `copperleaf/customers.csv`, `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv` | The data files are Copperleaf's own files in the local clone. They are not app-specific. **Keep:** every column, every row, every figure. These move with the clone. |
| **Policy section quotes** | Throughout step work files that quote `credit-and-collections-policy.md` §§2–11 | These are summaries/quotes of the owned policy. They would be rewritten against the same policy in the new app. |

**Summary of kept items:** Everything that is Copperleaf's own written rules, data, and project instructions — the KSoR, the Authority Envelope, the project data files, and the case-file patterns. These are "owned below the line."

---

## 2. What would Copperleaf LOSE (rented / app-specific)?

These are features that exist only in the Claude app and would not transfer:

| What it is | Why it is lost | Replacement needed |
|---|---|---|
| **Channels: the project chat** | The chat is in the Claude app, under the user's login. Rosa and Ben's use is "assumed, not set up." There is no email, team messaging, web portal, or API reaching the worker in the current setup. **Lost:** the shared chat thread, the Overview pane, the thread-starting mechanism, the per-chat memory context. | In the new app: set up a new project chat, invite Rosa and Ben (or create shared logins), establish a new thread-naming convention. |
| **Runtime: Claude harness + Sonnet 5.6** | The program that runs the task and the model it calls are Anthropic's rented service. **Lost:** the specific harness code, the model's behavior, the default medium effort, the 24 Dec 2026 runtime configuration. | In the new app: configure the equivalent harness and model (e.g., OpenAI's equivalent, or Claude via a different connector). The verb "executes" would still exist, but the implementation changes. |
| **Memory: Claude project Settings → Memory** | Memory is a feature of the Claude app service (Settings → Your Claude → Memory). It holds saved results, draft packs, hold flags from steps 3–9. **Lost:** whatever Memory currently holds about Copperleaf (previously drafted reminder emails, notes on disputes, hold proposals, figures from earlier step outputs). Per policy 10.2, bank details and contact names must already have been deleted; per policy 10.3, remembered text/email may not be treated as approval. | In the new app: set up the equivalent memory feature (or begin fresh). Delete anything that states a Copperleaf rule (rules belong in the KSoR, not memory). Edit anything wrong. Test with an incognito chat to see what the app knows without memory. |
| **Per-app thread/convention features** | Thread naming, standing instructions, the "Step 16" thread setup, the `Log:` habit. **Lost:** the standing instructions specific to this Claude project, the thread-naming convention, the `Log:` rows already typed by the user. | In the new app: re-establish the habit: start a named thread (e.g., "Step 16"), type `Log:` for each check, have Claude add the row. The habit is the worker's, not the app's — but the concrete setup is app-specific. |
| **Artifacts, Code execution, Web search connectors** (if applicable) | These are app-specific features. **Lost:** any connectors, artifacts, or code execution set up for this particular project in Claude. | In the new app: set up the new app's equivalents if needed for the worker's tasks. |

**Summary of lost items:** The Claude-specific chat runtime, Memory feature, and per-project conventions. These are "above the line" — rented from the app vendor.

---

## 3. What would Copperleaf HAVE TO SET UP AGAIN?

These are the items that must be recreated in the new app's workspace:

| What to set up | How it maps from the current Claude setup |
|---|---|
| **New project chat** | Create a new project in the other vendor's app. Invite Rosa and Ben (or arrange shared access). Establish the thread-naming convention (e.g., "Step 16"). |
| **New Memory state** | In the new app's settings, configure Memory (or begin fresh). Delete any Copperleaf rules that Memory might hold (they belong in the KSoR). Test with incognito chat. Load the five KSoR concepts into the new app's project via its connector feature (or upload them). |
| **Project data files** | Ensure `customers.csv`, `invoices.csv`, `payments-week-44.csv` are accessible from the new app. If the new app requires uploads, upload them. If it can link to a local clone, point it to `D:\ai-workers-bootcamp\learn-ai-at-work\copperleaf\`. |
| **Authority Envelope re-declaration** | In the new app, re-state the Authority Envelope (the table of actions with rungs and policy sections). This is the worker's own work, so it must be written afresh in the new app's project instructions, even though the content is the same. |
| **KSoR connector setup** | Load the five KSoR concepts (from step 20) into the new app's project, either via the app's connector feature (e.g., Google Drive folder) or by uploading them. Per the KSoR framework, only stable concepts in force are served. |
| **Standing instructions & Log habit** | Re-establish the habit: in the new thread, type `Log:` for each check; have Claude add the row with How I checked and Result. This habit is the worker's, but the concrete setup (which menu, which prompt) is app-specific. |
| **Skills & connectors** | If any skills (e.g., `copperleaf-reminder-drafting`, `copperleaf-month-end`) were configured for Claude, re-create their equivalents in the new app, or upload their source code (Python standard library only) if the new app supports skill imports. |
| **Test runs** | Run a small test job in the new app to verify: (a) the KSoR concepts are served correctly, (b) Memory doesn't override policy, (c) the Authority Envelope rungs are respected, (d) the four checks (recompute, trace, match, compare) can run. |

**Summary of set-up-again items:** Everything that is app-concrete — the chat, Memory, project data access, standing instructions, skills, and test verification. The *rules* stay; the *vehicle* changes.

---

## 4. What changes when Ben and Rosa (not only I) use the worker? (Chapter 4.10)

Chapter 4.10, "Find each layer in your own app," teaches that each layer maps to features in whatever app the worker runs in. When **Ben and Rosa** (not only the user) begin using the worker, the following changes apply across every layer:

| Layer | Change when Ben and Rosa also use the worker |
|---|---|
| **Channels** | The chat was "under my login. Use by Rosa and Ben is assumed, not set up." With multiple people: the chat must prove who is typing, or a shared login must be established, or separate threads must be used per person. Per policy 5.3, "No reminder may be sent by any tool automatically. A person reads and sends every customer message." With three people, the chat must make clear who is acting — or separate threads must be set up, each under a different login. |
| **Runtime** | Today it runs under the user's login with Claude Sonnet 5.6 at medium effort, chosen 24 December 2026. With Ben and Rosa: each person may have their own login, their own effort setting, their own model choice. The runtime needs to be configured for each person, or a shared service account must be used. The "harness" and "model" are rented — different people may rent different plans. |
| **Memory** | Today Memory may contain "saved results from previous runs." With multiple people: Memory should be per-project, not per-person, or each person must manage their own Memory and ensure no Copperleaf rules are stored in it (per policy 10.2–10.3). If Memory holds different things for different people, the KSoR must be the single source of truth, and each person must delete any rule-like text from their Memory. |
| **KSoR** | The KSoR is owned by Copperleaf, so the same policy and concepts apply to all three people. However, the **connector** that loads the KSoR into the app may differ: Rosa (as Finance Manager, the KSoR owner) may need to approve the connector setup, or the KSoR may be loaded via a shared Google Drive folder that all three can access. |
| **SSoR** | Per-step `case-file.md` files are the worker's own work. With three people: each person may create case files for their runs, or there must be a shared convention for where case files live and who checks them. The `status` column in `invoices.csv` is shared (it's a Copperleaf file), but case files may be personal. |
| **DSoR** | The Authority Envelope rules (rungs, policy references, never/Escalate) are the worker's own governance. With three people: the envelope must explicitly name who can approve what for each person. Per policy 11, section 11's approval table (Credit Controller → draft; Finance Manager → sign and send) must account for all three roles. The "never" rungs (send/contact anyone, post payments, change records) apply equally to all three, but the "recommend" and "escalate" rungs may have different people at each rung (e.g., Ben recommends, Rosa approves, Amira approves for limits >10,000). |
| **Channels (sign-offs)** | Per policy 5.3 and 11: final notices are signed by the Finance Manager by role only. With multiple people typing, the chat must signal "Finance Manager" by role, not by name. The same applies to hold proposals (Credit Controller proposes, Finance Manager approves). The worker's outputs must never imply a specific person is typing — the sign-off is by role. |

**Key principle from chapter 4.10:** Each layer maps to whatever the app provides. When the user base expands from one person to three, the *maps* change because the app's multi-user features (or lack thereof) change how each layer operates. The *rules* (KSoR, DSoR, standing rules) stay the same — they are Copperleaf's, not the app's — but the *implementation* in the app must be rethought for multiple people: shared logins vs separate accounts, shared Memory vs per-user Memory, shared chat vs separate threads, role-based sign-offs vs individual names.

---

## Finish-up: The Core Path Takeaway

If Copperleaf moved the Receivables Worker from Claude to the other vendor tomorrow:

- **Keep** (owned): KSoR policy + concepts, Authority Envelope + standing rules, data files (customers.csv, invoices.csv, payments-week-44.csv), DSoR authority rungs, case-file patterns, all policy section quotes.
- **Lose** (rented): Claude-specific chat, Claude Memory feature, runtime harness + Sonnet 5.6, per-app thread conventions, any app-specific skills/connectors/artifacts.
- **Set up again** in the new app: new project chat, new Memory state, re-load KSoR via connector, re-declare Authority Envelope in project instructions, re-establish `Log:` habit, test runs, re-create skills if needed.
- **When Ben and Rosa also use the worker**: every layer must be re-mapped for multi-user access — shared/chosen logins, role-based (not person-based) sign-offs, per-person or shared Memory with rules deleted, KSoR loaded via a shared connector, case-file conventions adjusted for multiple creators, DSoR rungs explicitly assigned to each role. The rules are constant; the vehicle changes.

*This move test is practice for the portability skill: the rules (KSoR, DSoR, Authority Envelope) are the owned part that transfers; the app-specific parts (channels, runtime, memory) are the rented part that must be recreated. Chapter 4.10 teaches that when the people change, the maps change — but the territory (Copperleaf's rules) does not.*