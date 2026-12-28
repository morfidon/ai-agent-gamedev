# Data Layout

Can the same update touch less unrelated data?

Read the [protocol](../../PROTOCOL.md). Keep the game read-only. Pin one target revision, player scenario and relevant device or design constraint. Apply the [experiment gates](../../workflows/optimization.md) to every proposal.

## Investigation

List fields read and written in one hot loop, their actual storage, ownership, access order and frequency. Compare a compact hot array, stable indices and an unchanged object graph. Account for conversion and synchronization.

## Challenge the idea

Model dense and sparse iteration plus insert, deletion, ID reuse and save round trips. Test ties, external references and event order across compaction.

## Deliverable

Give bytes touched as estimates with assumptions. Require profiling before attributing stalls to cache misses. Reject any option that changes identity or iteration semantics.

Separate observations from estimates. Report missing evidence and the smallest next test. A justified decision to keep the current design is a valid result.
