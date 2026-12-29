# Start a game review

Read the [protocol](PROTOCOL.md). Identify the target game, branch, revision and requested outcome. Keep the toolkit and game separate. If the branch is ambiguous, ask before attributing results to a build.

Default to Standard. Quick returns at most three supported findings. Standard and Deep report every distinct supported finding in scope. Deep adds history, dependencies, alternatives and a coverage ledger. Apply the [report format](templates/finding.md) to each finding.

## Route by goal

Select one [workflow](workflows/README.md) by the player's question. Read the linked specialist instructions in order. Apply an optional [player profile](personas/README.md) throughout. Keep one evidence ledger, merge duplicates and return a single answer. A profile describes a test perspective and cannot replace player observations.

- "Find first-use hitches and predictive loading opportunities" → [Hitch prevention](workflows/hitch-prevention.md)
- "Find similar bugs from old fixes" → [Learn from history](workflows/learn-from-history.md)
- "Stress a specific system" → [Choose a symptom](README.md#find-a-bug-by-symptom)
- "Shrink assets and preserve quality" → [Asset optimization](workflows/asset-optimization.md)
- "Only small, low-risk speedups" → [Quick Wins](workflows/quick-wins.md). Keep this tier even in Deep mode.
- "Compare costs before changing anything" → [Measured](workflows/measured.md)
- "Is a redesign warranted?" → [Structural](workflows/structural.md)
- "Which features work?" → [Reality check](workflows/reality.md)
- "What did the last AI change miss?" → [Implementation audit](workflows/implementation.md)
- "Use existing systems and older sources" → [Exploration](workflows/exploration.md)
- "Could more RAM reduce stalls?" → [Memory](workflows/memory.md)
- "Continue from yesterday" → [Persistent review](workflows/persistent.md)

For a narrow question use just one [specialist](CATALOG.md). If a workflow refers back to a source or experiment guide, apply its rules once. Honor the requested scope and stop when evidence runs out.

## Open-ended review

1. Read the [protocol](PROTOCOL.md) and the target project's rules. Pin the target branch and commit. Identify any local changes separately.
2. Inspect a recent gameplay diff, its callers and nearby tests. Name up to three candidate questions. Prefer direct evidence of lost progress, then blocked goals, then recurring friction. Break ties with the smallest reproducible case.
3. For an open-ended task only, show a ranked shortlist of up to three investigations. Score evidence, impact, fit to available time and tools, and actionability from 0 (absent) to 5 (strong). Show each input and compute fit = 8×evidence + 6×impact + 4×fit to budget + 2×actionability out of 100. Cite one signal per candidate. Select the highest fit, breaking ties by evidence then smaller scope. This estimates task fit, separate from confidence and finding priority. Follow an explicit user choice instead.
4. Choose one prompt from the [catalog](CATALOG.md). For example, route ownership changes to System Interaction, inconsistent cues to Visual State Consistency and repeated menu resets to Repetitive Action. Read the selected file and follow it.
5. Trace the normal route and one recovery path. Look for an existing safeguard or alternate input that would invalidate the concern. Stop if the evidence runs out.
6. Return the selected question, revision, inspected scope and all [findings](templates/finding.md) required by the selected mode. If none survives review, explain what ruled it out and what remains untested.

For a longer review use the [history workflow](workflows/persistent.md).
