# Explain a rule or production chain

**Bring** Question, item IDs, output target and units.

Resolve overrides before calculating. Skip arithmetic if the player asked only for a rule. Return a cited answer and proposed wiki correction.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Game Knowledge](../agents/knowledge/game-knowledge.md) — What rules actually apply in this build?
2. [Dependency Explorer](../agents/knowledge/dependency-explorer.md) — What must happen before this unlock?
3. [Production Calculator](../agents/knowledge/production-calculator.md) — How many machines sustain the requested output?
4. [Living Wiki](../agents/knowledge/living-wiki.md) — Which player instructions drifted from the current game?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py knowledge` from the toolkit root.
