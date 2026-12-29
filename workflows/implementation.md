# Audit a generated change

**Bring** Original request, base revision, candidate revision and test evidence.

Build one requirement ledger. Reuse the same counterexample across checks. Merge duplicate causes and report the minimum missing test.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [AI Implementation Auditor](../agents/implementation/ai-implementation-auditor.md) — Did a generated change deliver the requested experience?
2. [Requirement Coverage](../agents/implementation/requirement-coverage.md) — Which requirements are satisfied?
3. [Fake Implementation](../agents/implementation/fake-implementation.md) — Does apparent success have a real effect?
4. [Hardcoded Solution](../agents/implementation/hardcoded-solution.md) — Does the solution generalize beyond the fixture?
5. [Demo vs Gameplay](../agents/implementation/demo-vs-gameplay.md) — Can normal controls reproduce the showcase?
6. [Test Manipulation](../agents/implementation/test-manipulation.md) — Did the change weaken regression detection?
7. [Scope Creep](../agents/implementation/scope-creep.md) — Which changes are unrelated to the requested outcome?
8. [Unrequested Behavior Change](../agents/implementation/unrequested-behavior-change.md) — What else changed for existing players?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py implementation` from the toolkit root.
