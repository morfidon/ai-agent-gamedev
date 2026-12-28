# Transfer Cost

Would moving computation or data across CPU and GPU actually help?

Read the [protocol](../../PROTOCOL.md). Keep the game read-only. Pin one target revision, player scenario and relevant device or design constraint. Apply the [experiment gates](../../workflows/optimization.md) to every proposal.

## Investigation

Trace producer, consumer and every copy, format conversion, synchronization and readback. Quantify bytes per update and rate. Identify the first CPU consumer needing a GPU result.

## Challenge the idea

Compare leaving the computation in place, keeping immutable data near the consumer and updating only changed ranges. Include initial upload, worst-case full rewrite, synchronization stalls and CPU fallback.

## Deliverable

Show the critical path and any extra copies. Reject changes to numeric results, physics ownership or result timing. Require device measurements for a speed claim.

Separate observations from estimates. Report missing evidence and the smallest next test. A justified decision to keep the current design is a valid result.
