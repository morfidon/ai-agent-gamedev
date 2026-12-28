# VRAM Residency

Can retaining GPU resources avoid upload stalls?

Read the [protocol](../../PROTOCOL.md). Keep the game read-only. Pin one target revision, player scenario and relevant device or design constraint. Apply the [experiment gates](../../workflows/optimization.md) to every proposal.

## Investigation

Identify textures, meshes or buffers repeatedly uploaded. Trace handles, staging buffers, ownership, lifetime and existing residency policy. Determine whether dedicated and shared memory are distinguishable on the test device.

## Challenge the idea

Compare baseline with bounded retention of inactive resources while keeping identical geometry, mip choice and output. Record upload bytes, GPU time, frame tails, residency pressure and peak transient allocations during teleport and scene change.

## Deliverable

Distinguish logical resource size, allocations and measured residency. Avoid double-counting unified memory. Require safe release after in-flight use and a pressure fallback. Do not claim residency from handle lifetime alone.

Separate observations from estimates. Report missing evidence and the smallest next test. A justified decision to keep the current design is a valid result.
