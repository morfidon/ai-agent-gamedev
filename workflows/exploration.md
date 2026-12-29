# Improve exploration with existing mechanics

**Bring** Target area, player goal, source cutoff and forbidden changes.

Use existing mechanics only. Default to publications before 2022 for external inspiration. Keep historical sources, user feedback and current code distinct. Carry one surviving idea into an implementation plan and test.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [Game Knowledge](../agents/knowledge/game-knowledge.md) — What rules actually apply in this build?
2. [Feature Reality Check](../agents/knowledge/feature-reality-check.md) — Which requested features are actually playable?
3. [Historical Source Scout](../agents/13-historical-research/historical-source-scout.md) — Who solved this problem before the cutoff?
4. [Competitor Evolution](../agents/competitors/competitor-evolution.md) — Why did a mechanic change over time?
5. [Player Feedback Analysis](../agents/market/player-feedback-analysis.md) — Which reports describe the same underlying problem?
6. [Technique Transfer](../agents/13-historical-research/technique-transfer.md) — Which part of an older solution fits this exact game?
7. [Constraint Challenge](../agents/design/constraint-challenge.md) — What can improve while the specified constraint stays fixed?
8. [Game Identity](../spare-tokens/game-identity.md) — Does a proposed change support a stated design goal?
9. [Implementation Plan](../agents/design/implementation-plan.md) — How can the selected idea be implemented and verified?
10. [Verification Scenario](../agents/design/verification-scenario.md) — How can another person falsify this proposal?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py exploration` from the toolkit root.
