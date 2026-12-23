# Contract test: Role Contract, Draft 1

Tested 24 December 2026 with the four checks for a first draft (chapter 2.6). The same AI helped write the contract, so this is not an independent test. The contract was not changed.

| Check | Result | Line quoted from the contract | Note |
| --- | --- | --- | --- |
| 1. Every field has an entry or an open question | Pass | "**Evaluations:** Not set yet (see Open questions)." | Open question 1 covers it. "**Change log:**" is empty on purpose, as a first draft's should be. |
| 2. The owner is a person, not a team | Pass | "**Owner:** Rosa, Finance Manager." | |
| 3. Authority is written as verbs, one per action | Pass, with a weakness | "\| Post payments, change records or details, move money, delete \| never \| 1.2, 9.3 \|" | Each row has one rung, but several rows group actions. Splitting them would make each action easier to test. |
| 4. No AI vendor or model name outside runtime needs | Pass | "Claude Sonnet 5.6 at its default medium effort, chosen 24 December 2026." | This line is under Runtime needs; I found no vendor or model name elsewhere. |

These checks test how the contract is written. They do not show that each rung is right or that the worker will keep to it.

## Fresh-thread test

Not run yet.
