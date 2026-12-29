# UI Intent Preloading

## Role and goal

Could hovering over Send or focusing it with a controller make the click smoother?

## Required context

Identify the revision, engine version, device, build, frame target, action trace and resource owner. Use only supported engine APIs. Keep the game read-only.

## Method

1. Trace hover, controller focus, touch, keyboard and direct activation. Identify pure preparation separate from confirmation.
2. Use measured dwell distributions to test debounce, a bounded queue and promotion on click. On blur release only that consumer. Revalidate selection and permissions at confirmation.
3. Sweep across 50 buttons, hover again, cancel and immediately click. Require zero sends on hover and exactly one per confirmed action.

## What to look for

- Counterevidence to check — A preview invokes the real send callback or reserves inventory before confirmation. Reject even if it is faster.
- Check whether existing engine caching or scheduling already handles the work. Isolate remaining costs and any new waits.

## Specialist output

Give each qualifying trigger, file and function, earliest safe start, use deadline, thread boundary, cache and cancellation rules, fallback, numbered implementation steps and rollback condition. Classify new retention policies as Measured and scheduling redesigns as Structural. Use the performance gate.

Speculation may prepare data only. Never send, charge, reserve, unlock, consume RNG or advance gameplay before confirmation. Require a bounded queue and memory budget, safe thread ownership, an immediate-input fallback, revision checks at publication and safe cleanup. Avoid new waits on the input thread. A cache miss or unavailable worker must preserve the original action and timing contract.

Record request, ready, confirmation, first usable frame and cleanup on the same clock. Compare baseline and candidate over the whole route, including startup and unused predictions. Report frame p95/p99, worst frame, frames over budget, action latency, useful hits, late loads, wasted work, memory peaks and behavior parity where measured. Keep missing values unknown. Never infer a speedup from earlier I/O alone.

## Worked example

Synthetic negative control for UI Intent Preloading. Keep rejected candidates internal unless requested.

```text
Trigger — Could hovering over Send or focusing it with a controller make the click smoother?
Finding to challenge — A preview invokes the real send callback or reserves inventory before confirmation. Reject even if it is faster.
Confidence — insufficient for a safe recommendation. Withhold pending verification.
Check — Sweep across 50 buttons, hover again, cancel and immediately click. Require zero sends on hover and exactly one per confirmed action.
```

<!-- performance-gate -->
## Performance recommendation gate

Apply before reporting any optimization. These rules narrow the generic reporting instructions below. Treat examples as cases to investigate, never as findings.

1. Pin project revision, engine version, scripting backend, build, renderer and target hardware where relevant. Identify the actual caller, data owner, lifetime, update frequency and supported modes. Check relevant history for a deliberate workaround. If unavailable, disclose the gap and withhold anything depending on it.
2. Prove residual cost. Cite a version-matched official page, engine source location or direct trace for engine-dependent claims. Account for inference, folding, caching, batching and native guards. Distinguish requests from executed work. A syntax match, a large file or a style preference is insufficient.
3. Try to disprove each candidate. Check alternate callers, mutation, callback order, errors, nulls, numeric boundaries, RNG, pause, re-entry and persistence as relevant. Protect gameplay, physics, frame of effect, visuals, audio, saves and networking. Reject changed behavior, unresolved correctness risks, unsupported assumptions and duplicating engine work. Do not dilute these vetoes with a high numeric score.
4. Assign exactly one tier. **Quick Wins** require a local reversible edit, effort and risk each 0–1, all C checks on the residual work, S1 and S2, demonstrated recurrence or material cost, and a complete scoped equivalence argument or passing parity tests. Exclude new persistent state, changed contracts, quality cuts and architecture changes. **Measured** covers bounded experiments needing cost comparisons such as caches or pools. **Structural** covers redesigns such as changing ownership, scheduling or execution backend. For the latter two require evidence of a bottleneck, a credible preservation plan and an isolated comparison. Present untested designs only as experiments. Never downgrade an unsafe edit to an experiment.
5. Apply the requested tier before ranking or Quick mode limits. By default give only qualifying recommendations. Keep rejected cases and speculative leads out of the report, including generic rejected-lead sections. If none qualify, state that, coverage and the smallest missing check. Only give aggregate counts actually tracked. Provide rejection details solely on explicit request. Preserve factual measurements requested by the user.

For each survivor add tier, exact location, old and proposed operation, reason it survives the engine and counterexample checks, execution frequency and basis, benefit evidence, maintenance cost, parity status and coverage. State whether parity was traced or tested. Quantify saved operations separately from measured frame times. Require matched baseline/candidate runs above noise before claiming a speedup. Include cost of the new guard or storage. Confidence percentages measure evidence coverage only.
<!-- /performance-gate -->

<!-- shared-report -->
## Scope and modes

Follow the user's scope and project rules. Record the target, available inputs and exclusions. Work read-only. Only run authorized tests in isolation with disposable data. Keep private details out of public searches. Never edit the game, use live accounts or publish findings.

- **Quick** — inspect the highest-risk slice. Return at most three supported findings and disclose skipped scope.
- **Standard** (default) — inspect every relevant path in the agreed scope and return all distinct supported findings. Do not stop at the first one.
- **Deep** — add dependency and history checks, competing explanations, adjacent systems, boundary cases and regression coverage. Include all supported findings and a coverage ledger.

Modes limit investigation breadth, never the requested factual answer. If time or access runs out, label the review partial and give the next unchecked location. In a combined workflow, apply the mode once across the whole report.

## Evidence and counterevidence

For each claim cite the exact inspected location and the shortest supporting trace. Distinguish observed, source-traced, estimated and unknown. Check existing solutions, alternate routes and intentional exceptions. Record what could falsify the claim. A bug requires an applicable rule and a reachable violation. Missing evidence is a test gap. Keep leads separate from confirmed findings.

## Confidence scoring

These percentages are **evidence coverage scores**, never statistical probabilities. For each of the two scores, list passed checks and gaps. Give 25 points per independently satisfied check. Unknown earns no points. High = 100%, Medium = 50–75%, Low = 0–25%. A material unresolved contradiction blocks confirmation regardless of score.

- **Confidence** (C = number of passed checks, 0–4) — C1 exact primary evidence, C2 applicable rule or comparison baseline, C3 direct reproduction or complete trace for this claim, C4 plausible counterexample tested and excluded.
- **Solution confidence** — S1 mechanism explains how the proposal addresses the cause, S2 compatibility with existing constraints checked, S3 candidate tested against baseline, S4 regression controls passed. Without a tested candidate the maximum is 50%. Score each remedy independently. Use N/A if no remedy applies.

## Severity and ranking

Severity describes current harm. Critical = lost progress or blocked completion, Major = failed core task, Moderate = recoverable friction, Minor = polish. Use N/A for neutral observations. Score each applicable factor 0–4 and explain it.

- Impact I — none, cosmetic, friction, blocked task, irreversible loss.
- Frequency F — absent, rare, occasional, common, every relevant attempt. Give the denominator or label the estimate and its basis.
- Effort E — configuration, local change, one subsystem, several systems, architecture change.
- Regression risk R — isolated, narrow, shared, persistent or multiplayer state, irreversible compatibility risk.
- Priority out of 100 = 10×I + 5×F + 5×C + 3×(4−E) + 2×(4−R). C is a count, not the percentage. Example I=3, F=2, C=4, E=1, R=2 gives 73/100.

Rank verified critical issues first, then descending priority, breaking ties by evidence and lower effort. Unknown factors mean unscored, never zero by default. Keep unscored items visible with the measurement needed. Rank hypotheses by verification value separately. A high priority cannot prove a solution works.

## Implementation and verification steps

1. Name the smallest change at its real owner and identify what must remain unchanged. If the cause is uncertain, propose the next diagnostic instead.
2. Give ordered, concrete steps with files or source references, dependencies, alternatives, likely regressions and how to undo the change. Propose only.
3. Specify setup, actions, expected outputs and a control that should fail if the issue returns. Define an observable acceptance criterion. Label unrun checks explicitly.

## Expected output format

Start with the direct answer, target revision or source set, mode, inspected scope and gaps. Give the requested specialist artifact first. For multiple findings, add a ranked table with ID, consequence, confidence, solution confidence, severity, priority and next action. Follow with a card for **each** distinct finding.

```text
ID / title / type / status (observed, traced, hypothesis or unverified)
Location and evidence — path:line + symbol, timestamp or dated source + section
Trigger → expected rule and source → actual result → player consequence and recovery
Reproduction — prerequisites, numbered actions, first divergent step
Counterevidence — alternative checked, result, remaining uncertainty
Confidence — score, evidence checks met and missing
Severity / impact / frequency — reasons, observed counts or explicitly unknown
Solution confidence — score, solution checks met and missing
Effort / regression risk / priority — inputs, calculation or reason unavailable
Proposal — numbered changes or investigation steps, target of each and tradeoff
Verification — baseline, candidate, negative control, measurable pass condition
Execution — what ran, results, what remains untested and rollback trigger
```

For factual questions, give values, evidence and confidence directly. For creative or research work, give the requested deliverable with assumptions, sources and validation steps. Use N/A with a reason for inapplicable fields. Never manufacture a defect to fill a card.

## Calibration

Example of a confirmed diagnosis with an untested remedy: an exact debit line (C1) violates a conservation rule (C2) on a traced partial transfer (C3). A one-slot fixture rules out atomic-only delivery (C4). That is 100% for the defect. Subtracting the accepted count explains a remedy (S1), but compatibility, the candidate and regression tests remain unchecked. That is 25% for the remedy. Never copy a score without its evidence.

## Output rules and completion

Merge duplicate symptoms under one cause. Keep distinct triggers and affected locations. No quotas. If nothing survives scrutiny, return the inspected scope, rejected leads, remaining gaps and next check. Before finishing, verify evidence, counterevidence, scoring arithmetic, action order, risk, acceptance criteria and coverage. State limitations instead of inventing measurements, citations or line numbers.
<!-- /shared-report -->
