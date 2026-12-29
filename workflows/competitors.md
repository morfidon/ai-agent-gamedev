# Learn from other games and their updates

**Bring** Mechanic, comparable games, date range and target rules.

Trace one change across versions. Separate developer rationale from community reaction. Return one transferable principle and a counterexample.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Competitor Mechanics Research](../agents/competitors/competitor-mechanics-research.md) — How do comparable games solve this rule?
2. [Competitor UX Research](../agents/competitors/competitor-ux-research.md) — How is the next action communicated?
3. [Competitor Evolution](../agents/competitors/competitor-evolution.md) — Why did a mechanic change over time?
4. [Competitor Failure Research](../agents/competitors/competitor-failure-research.md) — Which reported problems could recur here?
5. [Technique Transfer](../agents/13-historical-research/technique-transfer.md) — Which part of an older solution fits this exact game?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py competitors` from the toolkit root.
