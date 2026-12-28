# Resume a history review

Read the [protocol](../PROTOCOL.md). Use one checkpoint per project and branch. Start from the [empty checkpoint](../templates/checkpoint.json). Save only to an authorized location outside the game or return the JSON in chat for the next invocation.

1. Verify project and branch. Record the current head. On the first pass set next_commit to head. Use first-parent history so a merge counts as one change.
2. If head advanced, queue new first-parent commits newest first, keeping the older cursor. Requeue affected reviewed features when their dependencies change. Deduplicate by revision and feature. If history diverged or is shallow, report the gap and preserve the original checkpoint.
3. Take pending work first, then the cursor. Default to three commits per invocation. Inspect the historical change and verify each concern against the current head using the [catalog](../CATALOG.md). Mark unrelated commits skipped with a reason.
4. After each finished item append revision, feature, dependencies, scope and outcome to reviewed. Remove a completed queue item or advance the cursor to its first parent. Leave interrupted work pending. At a verified root clear the cursor. Set complete only when both cursor and queue are empty.
5. Match findings by feature, trigger and violated rule. Keep status, evidence revision and reason. Reopen resolved issues only on fresh evidence. Preserve rejected suggestions unless their premise changed.
6. Return new findings, changed statuses, coverage gaps and the updated checkpoint. State whether it was saved. Stop at the requested limit.

Resume prompt

> Read workflows/persistent.md and my checkpoint. Review the next three commits against the current branch. Return only new or changed findings and the updated JSON.
