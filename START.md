# Find the next gameplay improvement

For a request about prior art or another shipped game, use [historical research](workflows/research.md). For CPU, GPU or memory tradeoffs, use [optimization experiments](workflows/optimization.md). For an open-ended review, follow these steps.

1. Read the [protocol](PROTOCOL.md) and the target project's rules. Pin the target branch and commit. Identify any local changes separately.
2. Inspect a recent gameplay diff, its callers and nearby tests. Name up to three candidate questions. Prefer direct evidence of lost progress, then blocked goals, then recurring friction. Break ties with the smallest reproducible case.
3. Choose one prompt from the [catalog](README.md). For example, route ownership changes to System Interaction, inconsistent cues to Visual State Consistency and repeated menu resets to Repetitive Action. Read the selected file and follow it.
4. Trace the normal route and one recovery path. Look for an existing safeguard or alternate input that would invalidate the concern. Stop if the evidence runs out.
5. Return the selected question, revision, inspected scope and at most one [finding](templates/finding.md). If none survives review, explain what ruled it out and what remains untested.

For a longer review use the [history workflow](workflows/persistent.md).
