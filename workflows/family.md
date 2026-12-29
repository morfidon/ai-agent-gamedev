# Check builder and explorer co-op

**Bring** Separate goals, shared milestone and supported modes.

Produce parallel player timelines. Test interruption, role swap and solo completion where supported. Identify only unavoidable waits.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Cooperative Family](../personas/cooperative-family.md) — Can players with different skill levels contribute together?
2. [Builder](../personas/builder.md) — Can a player realize and revise a design?
3. [Explorer](../personas/explorer.md) — What pulls a player off the main route?
4. [Cooperative Contribution](../agents/10-co-op/cooperative-contribution.md) — Can both players make progress toward a shared goal?
5. [Join and Disconnect](../agents/10-co-op/join-and-disconnect.md) — Does reconnecting preserve ownership and shared progress?
6. [Verification Scenario](../agents/design/verification-scenario.md) — How can another person falsify this proposal?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py family` from the toolkit root.
