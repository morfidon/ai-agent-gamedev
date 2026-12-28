# Work Scheduling

Which independent work can move off a critical frame?

Read the [protocol](../../PROTOCOL.md). Keep the game read-only. Pin one target revision, player scenario and relevant device or design constraint. Apply the [experiment gates](../../workflows/optimization.md) to every proposal.

## Investigation

Draw a dependency chain from request to first legal observation. Mark engine thread restrictions, synchronization points, deadlines and cancellation. Separate pure preparation from ordered publication.

## Challenge the idea

Test late completion, rapid reversal, scene teardown, pause, multiple cameras and worker saturation. Preserve the original point at which the result becomes visible. Specify a fallback if workers miss it.

## Deliverable

Return a schedule with deadlines, ordering and queue bounds. Reject hidden one-frame delays, reordered events and work that advances simulation early.

Separate observations from estimates. Report missing evidence and the smallest next test. A justified decision to keep the current design is a valid result.
