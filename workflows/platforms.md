# Check refresh rates and display support

**Bring** Supported devices, inputs and viewport matrix.

Separate physical devices from simulated settings. Mark unsupported configurations out of scope and missing evidence untested.

## Run in order

Read the [protocol](../PROTOCOL.md) and [evidence guide](../guides/evidence.md). Treat each step as a lens in one review. Pass the previous step's evidence and open questions forward. Skip irrelevant checks with a reason. Do not start nested workflows recursively.

1. [High Refresh Rate](../agents/hardware/high-refresh-rate.md) — Does gameplay depend on render cadence?
2. [Ultrawide Compatibility](../agents/hardware/ultrawide-compatibility.md) — Does extra width break framing or interaction?
3. [Steam Deck Readiness](../agents/hardware/steam-deck-readiness.md) — Can a handheld player complete the core loop?
4. [Background Application](../agents/hardware/background-application.md) — What changes when the game loses focus?
5. [Low End Hardware](../agents/hardware/low-end-hardware.md) — Can the minimum device sustain normal play?

## Hand back

Use the shared report format once. Merge duplicate causes across steps and keep all distinct findings in Standard and Deep. In Quick, select up to three across the whole workflow. Preserve the requested deliverable. For each issue, show evidence, both confidence scores with reasons, priority inputs, ordered next steps, risks and an acceptance test. Identify gaps and unrun checks. Keep the target read-only.

To assemble the brief locally, run `python3 review.py platforms` from the toolkit root.
