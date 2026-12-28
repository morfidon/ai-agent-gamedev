# Reintroduced Bug

Has a particular fixed defect returned?

Follow the [review protocol](../../PROTOCOL.md). Keep the target read-only. Pin the current revision. Inspect available history without changing branches. Record shallow history or missing discussion as a coverage gap.

## Investigate

Read the original failing case, fix and test. Match current preconditions and observable failure.

## Check the alternative

Compare the historical fix against the present path and test whether the original guard still applies.

## Return

Original revision, present counterexample or reason the old failure no longer applies.

Cite the inspected evidence. If the question remains open, identify the smallest missing observation and how to obtain it.
