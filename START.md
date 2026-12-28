# Start a game review

Read the [protocol](PROTOCOL.md). Identify the target game, branch, revision and requested outcome. Keep the toolkit and game separate. If the branch is ambiguous, ask before attributing results to a build.

## Route by goal

Select one [workflow](workflows/README.md) by the player's question. Read the linked specialist instructions in order. Apply an optional [player profile](personas/README.md) throughout. Keep one evidence ledger, merge duplicates and return a single answer. A profile describes a test perspective and cannot replace player observations.

- "Which features work?" → [Reality check](workflows/reality.md)
- "What did the last AI change miss?" → [Implementation audit](workflows/implementation.md)
- "Use existing systems and older sources" → [Exploration](workflows/exploration.md)
- "Could more RAM reduce stalls?" → [Memory](workflows/memory.md)
- "Continue from yesterday" → [Persistent review](workflows/persistent.md)

For a narrow question use just one [specialist](CATALOG.md). If a workflow refers back to a source or experiment guide, apply its rules once. Honor the requested scope and stop when evidence runs out.

## Open-ended review

1. Read the [protocol](PROTOCOL.md) and the target project's rules. Pin the target branch and commit. Identify any local changes separately.
2. Inspect a recent gameplay diff, its callers and nearby tests. Name up to three candidate questions. Prefer direct evidence of lost progress, then blocked goals, then recurring friction. Break ties with the smallest reproducible case.
3. Choose one prompt from the [catalog](CATALOG.md). For example, route ownership changes to System Interaction, inconsistent cues to Visual State Consistency and repeated menu resets to Repetitive Action. Read the selected file and follow it.
4. Trace the normal route and one recovery path. Look for an existing safeguard or alternate input that would invalidate the concern. Stop if the evidence runs out.
5. Return the selected question, revision, inspected scope and at most one [finding](templates/finding.md). If none survives review, explain what ruled it out and what remains untested.

For a longer review use the [history workflow](workflows/persistent.md).
