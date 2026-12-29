# Where else could a bug we fixed still happen?

Read the fix and its parent. Extract trigger, broken rule and guard. Verify each candidate on the requested current branch. Keep private details inside the source project. For repeated passes use [the checkpoint protocol](../workflows/persistent.md) from the repository root or return the revision cursor in chat. Skip cross-project checks without authorized material. Never copy private code or identifiers across projects.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Historical Bug Pattern Miner](../agents/33-learn-from-history/historical-bug-pattern-miner.md) — Did we fix the bug in one place and miss another?
2. [Cross Project Lessons](../agents/33-learn-from-history/cross-project-lessons.md) — Could a bug from my last game happen here too?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py learn-from-history --mode deep`
