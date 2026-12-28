# AI Agent GameDev

A train reaches a full warehouse carrying three crates. One slot opens. Where do the other two crates go?

Use these **43 read-only review prompts** with a coding assistant to investigate questions like this in your own game. Each prompt gives the assistant a specific player goal, a method, a verification scenario and a rule for deciding what the evidence supports.

## Start here

Give your assistant access to this folder and a game project. Set the target branch explicitly. Try this prompt first.

> Read ai-agent-gamedev/START.md. Review the current game branch. Pick one recent gameplay change and follow it through to the player-visible outcome. Show the strongest supported finding or explain what you checked. Keep the game read-only.

For a focused review, open any prompt below and provide the [review protocol](PROTOCOL.md). For a practice run, use the [three-crate exercise](examples/transfer.md). No engine installation is needed for that exercise.

| Goal | Start with |
| --- | --- |
| Review one change | [Quick review](START.md) |
| Work through older commits across sessions | [Resume an audit](workflows/persistent.md) |
| Supply project constraints | [Example profile](templates/profile.json) |
| Inspect scenes, signals and controls | [Godot notes](engines/godot.md) |
| Find pre-2022 solutions for this game | [Historical research](workflows/research.md) |
| Reduce frame spikes while preserving behavior | [Optimization experiments](workflows/optimization.md) |
| Trade RAM or VRAM for less rebuilding | [Terrain case study](examples/terrain.md) |
| Report a reproducible problem | [Finding template](templates/finding.md) |

These are Markdown instructions. Your assistant supplies file access and any authorized testing tools. Resuming requires a saved checkpoint and a new invocation. Nothing runs in the background.

## Try a specialist workflow

> Follow workflows/research.md. Find pre-2022 developer accounts of teaching resource flow without text. Compare them with the first broken production line in this game. Cite the relevant screen and source section.

> Follow workflows/optimization.md. Find three ways to remove work from the busiest simulation tick without changing outcomes, update order or visual fidelity. Try to disprove each one.

> Review the out-and-back travel route. Compare retaining prepared data in RAM with retaining render resources in VRAM. Keep the existing implementation as a control. Report unknown budgets instead of guessing them.

## Review catalog

### Gameplay completeness

- [Feature Completeness](agents/01-gameplay-completeness/feature-completeness.md) — Can the player finish the task and use its result?
- [System Interaction](agents/01-gameplay-completeness/system-interaction.md) — Does a handoff preserve resources under pressure?
- [Interrupted Action](agents/01-gameplay-completeness/interrupted-action.md) — Can an interrupted action leave stale state?

### Game feel

- [Action Feedback](agents/02-game-feel/action-feedback.md) — Can players distinguish success, rejection and delay?
- [Anticipation](agents/02-game-feel/anticipation.md) — Is a threat readable before the last safe response?

### Animation

- [Visual State Consistency](agents/03-animation/visual-state-consistency.md) — Which states require different player decisions but look identical?
- [Missing Animation](agents/03-animation/missing-animation.md) — Does a gameplay event produce an unintended visual jump?

### Interface

- [Information Redundancy](agents/04-interface/information-redundancy.md) — Can a repeated message disappear without hiding a decision?
- [Controller Navigation](agents/04-interface/controller-navigation.md) — Can a player finish and back out using only a controller?

### Quality of life

- [Repetitive Action](agents/05-quality-of-life/repetitive-action.md) — Which repeated inputs add no new decision?
- [Error Recovery](agents/05-quality-of-life/error-recovery.md) — Can players fix a mistake without losing unrelated progress?

### Progression

- [Core Gameplay Loop](agents/06-progression/core-gameplay-loop.md) — Does a reward enable another meaningful action?
- [Progression Bottleneck](agents/06-progression/progression-bottleneck.md) — Can a reachable state block all paths to the next goal?

### Economy

- [Automation Value](agents/07-economy/automation-value.md) — When does automation repay its cost?
- [Recipe Balance](agents/07-economy/recipe-balance.md) — Does one recipe dominate under realistic constraints?

### Exploration

- [Curiosity and Discovery](agents/08-exploration/curiosity-and-discovery.md) — Can a player notice, reach and benefit from a destination?
- [Player Expectation](agents/08-exploration/player-expectation.md) — Do similar objects teach conflicting interaction rules?

### Audio

- [Audio State](agents/09-audio/audio-state.md) — Does sound track the current state across transitions?
- [Audio Repetition](agents/09-audio/audio-repetition.md) — Can frequent sounds obscure higher priority cues?

### Co-op

- [Cooperative Contribution](agents/10-co-op/cooperative-contribution.md) — Can both players make progress toward a shared goal?
- [Join and Disconnect](agents/10-co-op/join-and-disconnect.md) — Does reconnecting preserve ownership and shared progress?

### Performance

- [Simulation Scaling](agents/11-performance/simulation-scaling.md) — Which work grows fastest as the world expands?
- [Frame Budget](agents/11-performance/frame-budget.md) — Where do long frames occur during ordinary play?

### Release QA

- [Save and Load Integrity](agents/12-release-qa/save-and-load-integrity.md) — Does loading preserve the next valid action?
- [Localization Layout](agents/12-release-qa/localization-layout.md) — Can every supported player read and activate the intended action?

### Historical research

- [Historical Source Scout](agents/13-historical-research/historical-source-scout.md) — Who solved this problem before the cutoff?
- [Shipped Game Case Study](agents/13-historical-research/shipped-game-case-study.md) — How did another game handle a comparable constraint?
- [Technique Transfer](agents/13-historical-research/technique-transfer.md) — Which part of an older solution fits this exact game?

### Behavior-preserving optimization

- [Alternative Algorithms](agents/14-behavior-preserving-optimization/alternative-algorithms.md) — Can a different representation eliminate work without changing results?
- [Repeated Work](agents/14-behavior-preserving-optimization/repeated-work.md) — Which repeated computation can safely reuse a prior result?
- [Data Layout](agents/14-behavior-preserving-optimization/data-layout.md) — Can the same update touch less unrelated data?
- [Work Scheduling](agents/14-behavior-preserving-optimization/work-scheduling.md) — Which independent work can move off a critical frame?
- [Behavior Equivalence](agents/14-behavior-preserving-optimization/behavior-equivalence.md) — What observable difference would disqualify a faster variant?

### Memory and residency

- [RAM Reuse](agents/15-memory-and-residency/ram-reuse.md) — Would storing more CPU-side data avoid expensive reconstruction?
- [VRAM Residency](agents/15-memory-and-residency/vram-residency.md) — Can retaining GPU resources avoid upload stalls?
- [Transfer Cost](agents/15-memory-and-residency/transfer-cost.md) — Would moving computation or data across CPU and GPU actually help?
- [Memory Budget Sweep](agents/15-memory-and-residency/memory-budget-sweep.md) — How much extra memory buys a useful reduction in frame spikes?

### Spare tokens

- [Forgotten Feature](spare-tokens/forgotten-feature.md) — Did later changes invalidate an older feature?
- [Interaction Matrix](spare-tokens/interaction-matrix.md) — Which intended pairs of systems lack evidence of a working handoff?
- [First Ten Minutes](spare-tokens/first-ten-minutes.md) — How quickly can a new player make a meaningful decision?
- [Hundredth Time](spare-tokens/hundredth-time.md) — Does the interaction stay useful with repetition?
- [Remove Something](spare-tokens/remove-something.md) — Which element can be removed with the least loss?
- [Game Identity](spare-tokens/game-identity.md) — Does a proposed change support a stated design goal?

## Contributing

Include a case the reviewer should catch and a similar case it should leave alone. Use synthetic examples or material you have permission to share. Keep private game data out of reports posted publicly.

Related project: [AI Agents for Codebase Auditing](https://github.com/morfidon/ai-agents).
