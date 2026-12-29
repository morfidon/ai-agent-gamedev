# Does the hit land when I see it?

Align simulation ticks, rendered frames and audio timestamps for the same action ID.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Visual Logic Desynchronization](../agents/21-animation-sync/visual-logic-desynchronization.md) — Why does the explosion happen before I reach the wall?
2. [Animation Event Timing](../agents/21-animation-sync/animation-event-timing.md) — Can a skipped frame swallow an event?
3. [Impact Frame](../agents/21-animation-sync/impact-frame.md) — Does the sound match the exact frame of contact?
4. [Delayed Feedback](../agents/21-animation-sync/delayed-feedback.md) — Why does a successful click feel ignored?
5. [Animation Interruption](../agents/21-animation-sync/animation-interruption.md) — What happens if I dash halfway through a reload?
6. [Visual State Transitions](../agents/21-animation-sync/visual-state-transitions.md) — Can a character look frozen after thawing?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py animation-sync --mode deep`
