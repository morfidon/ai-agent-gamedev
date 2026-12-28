# AI Agent GameDev

**What can a player actually do in this build?** A demo can unlock a drill with one call. A player needs to find the ore, reach the workbench, craft the drill and use it. These reviews follow the whole route.

Choose from **19 workflows**, **111 specialist prompts** and **10 player profiles**. Use them with a coding assistant that can read this toolkit and your game. The reviews leave the game unchanged.

[All agents](#individual-agents) · [Player profiles](#player-profiles) · [Workflows](#choose-a-workflow) · [CLI setup](#assemble-a-brief-locally)

## Choose one agent

Click a name below to open its instructions. To stay in control, give your assistant the exact file and a narrow question.

> Read ai-agent-gamedev/PROTOCOL.md and use only ai-agent-gamedev/agents/implementation/demo-vs-gameplay.md. Can a player unlock the drill without debug commands? Trace the controls and report missing evidence. Stop after this check.

Or copy a CLI option from the tables and append it to `python3 review.py` from the toolkit root.

```sh
python3 review.py --agent demo-vs-gameplay
python3 review.py --agent ram-reuse
```

Each command prints one specialist brief with the shared review rules. Give it to your assistant along with the target branch and question. Use `--agent` on its own.

## Individual agents

| Area | Jump to a specialty |
| --- | --- |
| Game design | [Gameplay completeness](#gameplay-completeness) · [Game feel](#game-feel) · [Progression](#progression) · [Economy](#economy) · [Exploration](#exploration) · [Design](#design) · [Spare tokens](#spare-tokens) |
| Player experience | [Interface](#interface) · [Quality of life](#quality-of-life) · [Co-op](#co-op) · [Animation](#animation) · [Visuals](#visuals) · [Audio playback](#audio-playback) · [Sound design](#sound-design) |
| Engineering | [Performance](#performance) · [Behavior-preserving optimization](#behavior-preserving-optimization) · [Memory and residency](#memory-and-residency) · [Hardware](#hardware) · [Release QA](#release-qa) · [Implementation](#implementation) · [Commit history](#commit-history) |
| Research and publishing | [Game knowledge](#game-knowledge) · [Historical research](#historical-research) · [Competitors](#competitors) · [Steam and content](#steam-and-content) |

### Gameplay completeness

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Feature Completeness](agents/01-gameplay-completeness/feature-completeness.md) | Can the player finish the task and use its result? | `--agent feature-completeness` |
| [System Interaction](agents/01-gameplay-completeness/system-interaction.md) | Does a handoff preserve resources under pressure? | `--agent system-interaction` |
| [Interrupted Action](agents/01-gameplay-completeness/interrupted-action.md) | Can an interrupted action leave stale state? | `--agent interrupted-action` |

### Game feel

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Action Feedback](agents/02-game-feel/action-feedback.md) | Can players distinguish success, rejection and delay? | `--agent action-feedback` |
| [Anticipation](agents/02-game-feel/anticipation.md) | Is a threat readable before the last safe response? | `--agent anticipation` |

### Progression

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Core Gameplay Loop](agents/06-progression/core-gameplay-loop.md) | Does a reward enable another meaningful action? | `--agent core-gameplay-loop` |
| [Progression Bottleneck](agents/06-progression/progression-bottleneck.md) | Can a reachable state block all paths to the next goal? | `--agent progression-bottleneck` |

### Economy

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Automation Value](agents/07-economy/automation-value.md) | When does automation repay its cost? | `--agent automation-value` |
| [Recipe Balance](agents/07-economy/recipe-balance.md) | Does one recipe dominate under realistic constraints? | `--agent recipe-balance` |

### Exploration

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Curiosity and Discovery](agents/08-exploration/curiosity-and-discovery.md) | Can a player notice, reach and benefit from a destination? | `--agent curiosity-and-discovery` |
| [Player Expectation](agents/08-exploration/player-expectation.md) | Do similar objects teach conflicting interaction rules? | `--agent player-expectation` |

### Design

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Constraint Challenge](agents/design/constraint-challenge.md) | What can improve while the specified constraint stays fixed? | `--agent constraint-challenge` |
| [Implementation Plan](agents/design/implementation-plan.md) | How can the selected idea be implemented and verified? | `--agent implementation-plan` |
| [Verification Scenario](agents/design/verification-scenario.md) | How can another person falsify this proposal? | `--agent verification-scenario` |

### Spare tokens

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Forgotten Feature](spare-tokens/forgotten-feature.md) | Did later changes invalidate an older feature? | `--agent forgotten-feature` |
| [Interaction Matrix](spare-tokens/interaction-matrix.md) | Which intended pairs of systems lack evidence of a working handoff? | `--agent interaction-matrix` |
| [First Ten Minutes](spare-tokens/first-ten-minutes.md) | How quickly can a new player make a meaningful decision? | `--agent first-ten-minutes` |
| [Hundredth Time](spare-tokens/hundredth-time.md) | Does the interaction stay useful with repetition? | `--agent hundredth-time` |
| [Remove Something](spare-tokens/remove-something.md) | Which element can be removed with the least loss? | `--agent remove-something` |
| [Game Identity](spare-tokens/game-identity.md) | Does a proposed change support a stated design goal? | `--agent game-identity` |

### Interface

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Information Redundancy](agents/04-interface/information-redundancy.md) | Can a repeated message disappear without hiding a decision? | `--agent information-redundancy` |
| [Controller Navigation](agents/04-interface/controller-navigation.md) | Can a player finish and back out using only a controller? | `--agent controller-navigation` |

### Quality of life

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Repetitive Action](agents/05-quality-of-life/repetitive-action.md) | Which repeated inputs add no new decision? | `--agent repetitive-action` |
| [Error Recovery](agents/05-quality-of-life/error-recovery.md) | Can players fix a mistake without losing unrelated progress? | `--agent error-recovery` |

### Co-op

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Cooperative Contribution](agents/10-co-op/cooperative-contribution.md) | Can both players make progress toward a shared goal? | `--agent cooperative-contribution` |
| [Join and Disconnect](agents/10-co-op/join-and-disconnect.md) | Does reconnecting preserve ownership and shared progress? | `--agent join-and-disconnect` |

### Animation

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Visual State Consistency](agents/03-animation/visual-state-consistency.md) | Which states require different player decisions but look identical? | `--agent visual-state-consistency` |
| [Missing Animation](agents/03-animation/missing-animation.md) | Does a gameplay event produce an unintended visual jump? | `--agent missing-animation` |

### Visuals

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Lighting Quality](agents/visuals/lighting-quality.md) | Does lighting reveal the action? | `--agent lighting-quality` |
| [Material Quality](agents/visuals/material-quality.md) | Can players distinguish interactive materials? | `--agent material-quality` |
| [Geometry Detail](agents/visuals/geometry-detail.md) | Where would geometry detail actually show? | `--agent geometry-detail` |
| [Environmental Density](agents/visuals/environmental-density.md) | Where does decoration help or hinder navigation? | `--agent environmental-density` |
| [Color Harmony](agents/visuals/color-harmony.md) | Are color roles consistent across environments? | `--agent color-harmony` |
| [Visual Readability](agents/visuals/visual-readability.md) | Can a target be picked out in motion? | `--agent visual-readability` |
| [Art Direction Consistency](agents/visuals/art-direction-consistency.md) | Which asset breaks the established visual language? | `--agent art-direction-consistency` |
| [Visual Performance Tradeoff](agents/visuals/visual-performance-tradeoff.md) | What does each effect cost for the visible benefit? | `--agent visual-performance-tradeoff` |
| [Visual Improvement Research](agents/visuals/visual-improvement-research.md) | Which proven art technique fits this exact scene? | `--agent visual-improvement-research` |
| [Before and After Director](agents/visuals/before-and-after-director.md) | Which shot would actually show this change? | `--agent before-and-after-director` |
| [Blind Comparison](agents/visuals/blind-comparison.md) | Which anonymous variant best meets predetermined criteria? | `--agent blind-comparison` |

### Audio playback

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Audio State](agents/09-audio/audio-state.md) | Does sound track the current state across transitions? | `--agent audio-state` |
| [Audio Repetition](agents/09-audio/audio-repetition.md) | Can frequent sounds obscure higher priority cues? | `--agent audio-repetition` |

### Sound design

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Audio Quality Review](agents/sound/audio-quality-review.md) | Does the actual recording work in the mix? | `--agent audio-quality-review` |
| [Missing Audio Opportunity](agents/sound/missing-audio-opportunity.md) | Which player decision lacks an audible cue? | `--agent missing-audio-opportunity` |
| [Sound Identity](agents/sound/sound-identity.md) | Do related events share a recognizable vocabulary? | `--agent sound-identity` |
| [Music Direction](agents/sound/music-direction.md) | Does the score support the current activity? | `--agent music-direction` |
| [Adaptive Music](agents/sound/adaptive-music.md) | Do musical transitions survive rapid state changes? | `--agent adaptive-music` |
| [Audio Generation Brief](agents/sound/audio-generation-brief.md) | What original sound should be commissioned? | `--agent audio-generation-brief` |

### Performance

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Simulation Scaling](agents/11-performance/simulation-scaling.md) | Which work grows fastest as the world expands? | `--agent simulation-scaling` |
| [Frame Budget](agents/11-performance/frame-budget.md) | Where do long frames occur during ordinary play? | `--agent frame-budget` |

### Behavior-preserving optimization

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Alternative Algorithms](agents/14-behavior-preserving-optimization/alternative-algorithms.md) | Can a different representation eliminate work without changing results? | `--agent alternative-algorithms` |
| [Repeated Work](agents/14-behavior-preserving-optimization/repeated-work.md) | Which repeated computation can safely reuse a prior result? | `--agent repeated-work` |
| [Data Layout](agents/14-behavior-preserving-optimization/data-layout.md) | Can the same update touch less unrelated data? | `--agent data-layout` |
| [Work Scheduling](agents/14-behavior-preserving-optimization/work-scheduling.md) | Which independent work can move off a critical frame? | `--agent work-scheduling` |
| [Behavior Equivalence](agents/14-behavior-preserving-optimization/behavior-equivalence.md) | What observable difference would disqualify a faster variant? | `--agent behavior-equivalence` |

### Memory and residency

| Agent | Review question | CLI option |
| --- | --- | --- |
| [RAM Reuse](agents/15-memory-and-residency/ram-reuse.md) | Would storing more CPU-side data avoid expensive reconstruction? | `--agent ram-reuse` |
| [VRAM Residency](agents/15-memory-and-residency/vram-residency.md) | Can retaining GPU resources avoid upload stalls? | `--agent vram-residency` |
| [Transfer Cost](agents/15-memory-and-residency/transfer-cost.md) | Would moving computation or data across CPU and GPU actually help? | `--agent transfer-cost` |
| [Memory Budget Sweep](agents/15-memory-and-residency/memory-budget-sweep.md) | How much extra memory buys a useful reduction in frame spikes? | `--agent memory-budget-sweep` |

### Hardware

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Hardware Utilization](agents/hardware/hardware-utilization.md) | Which resource constrains this scene? | `--agent hardware-utilization` |
| [CPU vs GPU Workload](agents/hardware/cpu-vs-gpu-workload.md) | Where should this calculation run? | `--agent cpu-vs-gpu-workload` |
| [Multicore Opportunity](agents/hardware/multicore-opportunity.md) | Can independent jobs shorten the critical path? | `--agent multicore-opportunity` |
| [High Refresh Rate](agents/hardware/high-refresh-rate.md) | Does gameplay depend on render cadence? | `--agent high-refresh-rate` |
| [Low End Hardware](agents/hardware/low-end-hardware.md) | Can the minimum device sustain normal play? | `--agent low-end-hardware` |
| [Steam Deck Readiness](agents/hardware/steam-deck-readiness.md) | Can a handheld player complete the core loop? | `--agent steam-deck-readiness` |
| [Ultrawide Compatibility](agents/hardware/ultrawide-compatibility.md) | Does extra width break framing or interaction? | `--agent ultrawide-compatibility` |
| [Background Application](agents/hardware/background-application.md) | What changes when the game loses focus? | `--agent background-application` |
| [Loading Strategy](agents/hardware/loading-strategy.md) | Can preparation hide work without stale state? | `--agent loading-strategy` |

### Release QA

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Save and Load Integrity](agents/12-release-qa/save-and-load-integrity.md) | Does loading preserve the next valid action? | `--agent save-and-load-integrity` |
| [Localization Layout](agents/12-release-qa/localization-layout.md) | Can every supported player read and activate the intended action? | `--agent localization-layout` |

### Implementation

| Agent | Review question | CLI option |
| --- | --- | --- |
| [AI Implementation Auditor](agents/implementation/ai-implementation-auditor.md) | Did a generated change deliver the requested experience? | `--agent ai-implementation-auditor` |
| [Requirement Coverage](agents/implementation/requirement-coverage.md) | Which requirements are satisfied? | `--agent requirement-coverage` |
| [Fake Implementation](agents/implementation/fake-implementation.md) | Does apparent success have a real effect? | `--agent fake-implementation` |
| [Hardcoded Solution](agents/implementation/hardcoded-solution.md) | Does the solution generalize beyond the fixture? | `--agent hardcoded-solution` |
| [Demo vs Gameplay](agents/implementation/demo-vs-gameplay.md) | Can normal controls reproduce the showcase? | `--agent demo-vs-gameplay` |
| [Test Manipulation](agents/implementation/test-manipulation.md) | Did the change weaken regression detection? | `--agent test-manipulation` |
| [Scope Creep](agents/implementation/scope-creep.md) | Which changes are unrelated to the requested outcome? | `--agent scope-creep` |
| [Unrequested Behavior Change](agents/implementation/unrequested-behavior-change.md) | What else changed for existing players? | `--agent unrequested-behavior-change` |
| [Existing Solution Finder](agents/implementation/existing-solution-finder.md) | Does the project already solve this problem? | `--agent existing-solution-finder` |

### Commit history

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Forgotten TODO](agents/history/forgotten-todo.md) | Which old notes still describe reachable work? | `--agent forgotten-todo` |
| [Temporary Solution](agents/history/temporary-solution.md) | Which workaround has outlived its original constraint? | `--agent temporary-solution` |
| [Regression Hunter](agents/history/regression-hunter.md) | Which previously supported behavior disappeared? | `--agent regression-hunter` |
| [Feature Orphan](agents/history/feature-orphan.md) | Which feature has no player entry point? | `--agent feature-orphan` |
| [Repeated Fix](agents/history/repeated-fix.md) | Why does the same symptom keep returning? | `--agent repeated-fix` |
| [Reintroduced Bug](agents/history/reintroduced-bug.md) | Has a particular fixed defect returned? | `--agent reintroduced-bug` |
| [Decision Archaeology](agents/history/decision-archaeology.md) | Why was this design chosen? | `--agent decision-archaeology` |
| [Parallel Implementation](agents/history/parallel-implementation.md) | Where did two versions of one rule diverge? | `--agent parallel-implementation` |

### Game knowledge

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Game Knowledge](agents/knowledge/game-knowledge.md) | What rules actually apply in this build? | `--agent game-knowledge` |
| [Living Wiki](agents/knowledge/living-wiki.md) | Which player instructions drifted from the current game? | `--agent living-wiki` |
| [Production Calculator](agents/knowledge/production-calculator.md) | How many machines sustain the requested output? | `--agent production-calculator` |
| [Game Statistics](agents/knowledge/game-statistics.md) | How much content can players reach? | `--agent game-statistics` |
| [Dependency Explorer](agents/knowledge/dependency-explorer.md) | What must happen before this unlock? | `--agent dependency-explorer` |
| [Feature Reality Check](agents/knowledge/feature-reality-check.md) | Which requested features are actually playable? | `--agent feature-reality-check` |

### Historical research

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Historical Source Scout](agents/13-historical-research/historical-source-scout.md) | Who solved this problem before the cutoff? | `--agent historical-source-scout` |
| [Shipped Game Case Study](agents/13-historical-research/shipped-game-case-study.md) | How did another game handle a comparable constraint? | `--agent shipped-game-case-study` |
| [Technique Transfer](agents/13-historical-research/technique-transfer.md) | Which part of an older solution fits this exact game? | `--agent technique-transfer` |

### Competitors

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Competitor Mechanics Research](agents/competitors/competitor-mechanics-research.md) | How do comparable games solve this rule? | `--agent competitor-mechanics-research` |
| [Competitor UX Research](agents/competitors/competitor-ux-research.md) | How is the next action communicated? | `--agent competitor-ux-research` |
| [Competitor Failure Research](agents/competitors/competitor-failure-research.md) | Which reported problems could recur here? | `--agent competitor-failure-research` |
| [Competitor Evolution](agents/competitors/competitor-evolution.md) | Why did a mechanic change over time? | `--agent competitor-evolution` |
| [Cross Genre Inspiration](agents/competitors/cross-genre-inspiration.md) | Can another genre solve the same player decision? | `--agent cross-genre-inspiration` |
| [Missing Opportunity](agents/competitors/missing-opportunity.md) | What recurring need remains underserved? | `--agent missing-opportunity` |
| [Steam Review Mining](agents/competitors/steam-review-mining.md) | What patterns recur in public Steam reviews? | `--agent steam-review-mining` |

### Steam and content

| Agent | Review question | CLI option |
| --- | --- | --- |
| [Market Niche Research](agents/market/market-niche-research.md) | Which audience has a specific unmet need? | `--agent market-niche-research` |
| [Unique Selling Point](agents/market/unique-selling-point.md) | What can this build demonstrate that matters? | `--agent unique-selling-point` |
| [Steam Tag Research](agents/market/steam-tag-research.md) | Which tags describe the actual loop? | `--agent steam-tag-research` |
| [Trailer Opportunity](agents/market/trailer-opportunity.md) | Which moment shows the game's appeal quickly? | `--agent trailer-opportunity` |
| [Screenshot Director](agents/market/screenshot-director.md) | Which frames communicate distinct player goals? | `--agent screenshot-director` |
| [Store Promise Audit](agents/market/store-promise-audit.md) | Can a buyer reproduce each advertised claim? | `--agent store-promise-audit` |
| [Demo Conversion](agents/market/demo-conversion.md) | What reason does the demo give to continue? | `--agent demo-conversion` |
| [Content Opportunity](agents/market/content-opportunity.md) | Which recent change could teach a useful lesson? | `--agent content-opportunity` |
| [Player Feedback Analysis](agents/market/player-feedback-analysis.md) | Which reports describe the same underlying problem? | `--agent player-feedback-analysis` |

## Player profiles

Use a profile with a workflow, for example `python3 review.py playtest --persona explorer`.

- [Explorer](personas/explorer.md) — What pulls a player off the main route?
- [Builder](personas/builder.md) — Can a player realize and revise a design?
- [Optimizer](personas/optimizer.md) — Can players diagnose lost throughput?
- [Completionist](personas/completionist.md) — Can every promised collectible still be obtained?
- [Casual Player](personas/casual-player.md) — Can a short session end with visible progress?
- [Young Player](personas/young-player.md) — Which actions depend on reading long instructions?
- [Returning Player](personas/returning-player.md) — Can someone resume a save after a month away?
- [Cooperative Family](personas/cooperative-family.md) — Can players with different skill levels contribute together?
- [Speedrunner](personas/speedrunner.md) — Which legal shortcuts bypass a required dependency?
- [Creative Player](personas/creative-player.md) — Can unrelated systems combine into an original use?

## Choose a workflow

For a multi-step review, choose a task below. If you want the assistant to select a workflow, start with [START.md](START.md). To continue a previous audit, use [Persistent review](workflows/persistent.md).

| Question or task | CLI name |
| --- | --- |
| [What can players actually do?](workflows/reality.md) | `reality` |
| [Explain a rule or production chain](workflows/knowledge.md) | `knowledge` |
| [Improve exploration with existing mechanics](workflows/exploration.md) | `exploration` |
| [Solve a problem under a hard constraint](workflows/alternatives.md) | `alternatives` |
| [Learn from other games and their updates](workflows/competitors.md) | `competitors` |
| [Turn public reviews into tests](workflows/reviews.md) | `reviews` |
| [Review a session from a player perspective](workflows/playtest.md) | `playtest` |
| [Check builder and explorer co-op](workflows/family.md) | `family` |
| [Improve one scene without new assets](workflows/art.md) | `art` |
| [Plan a fair before and after comparison](workflows/comparison.md) | `comparison` |
| [Audit a generated change](workflows/implementation.md) | `implementation` |
| [Understand a repeated regression](workflows/history.md) | `history` |
| [Diagnose frame time on a device](workflows/hardware.md) | `hardware` |
| [Spend memory to reduce stalls](workflows/memory.md) | `memory` |
| [Check refresh rates and display support](workflows/platforms.md) | `platforms` |
| [Find a useful sound change](workflows/audio.md) | `audio` |
| [Plan adaptive music](workflows/music.md) | `music` |
| [Check a game's market positioning](workflows/steam.md) | `steam` |
| [Turn commits into video ideas](workflows/content.md) | `content` |

## Assemble a brief locally

No installation is required to use the Markdown files. The optional helper uses Python 3.9+ and the standard library. Run it from this repository.

```sh
python3 review.py
python3 review.py reality
python3 review.py playtest --persona returning-player
python3 review.py exploration --persona explorer
python3 review.py --check
```

On Windows use `py -3` in place of `python3`. Give the printed brief, your question and the target project to your assistant. Keep the toolkit accessible for referenced files. The helper assembles instructions and checks local links. Your assistant supplies reasoning, browsing and authorized testing. There is no background process.

## Try it without a game

- [Three crates and one free slot](examples/transfer.md) — a partial transfer that loses cargo.
- [Returning to a valley](examples/terrain.md) — test a cache against a deliberately stale result.
- [A drill unlocked only in the demo](examples/drill.md) — distinguish proof from missing coverage.

## Reference

[Godot review notes](engines/godot.md) · [Historical sources](workflows/research.md) · [Performance experiments](workflows/optimization.md) · [Finding template](templates/finding.md) · [Example profile](templates/profile.json)

The original numbered agent paths and [Spare Tokens](spare-tokens/) remain available. When contributing, include a case the reviewer should catch and a similar case it should leave alone. Use synthetic examples or material you have permission to share.

Related project: [AI Agents for Codebase Auditing](https://github.com/morfidon/ai-agents).
