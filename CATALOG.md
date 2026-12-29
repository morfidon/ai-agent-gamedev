# Agent catalog

[Choose a task](workflows/README.md) · [Review protocol](PROTOCOL.md) · [Player profiles](personas/README.md)


## Gameplay completeness

- [Feature Completeness](agents/01-gameplay-completeness/feature-completeness.md) — Can the player finish the task and use its result?
- [System Interaction](agents/01-gameplay-completeness/system-interaction.md) — Does a handoff preserve resources under pressure?
- [Interrupted Action](agents/01-gameplay-completeness/interrupted-action.md) — Can an interrupted action leave stale state?

## Game feel

- [Action Feedback](agents/02-game-feel/action-feedback.md) — Can players distinguish success, rejection and delay?
- [Anticipation](agents/02-game-feel/anticipation.md) — Is a threat readable before the last safe response?

## Animation

- [Visual State Consistency](agents/03-animation/visual-state-consistency.md) — Which states require different player decisions but look identical?
- [Missing Animation](agents/03-animation/missing-animation.md) — Does a gameplay event produce an unintended visual jump?

## Interface

- [Information Redundancy](agents/04-interface/information-redundancy.md) — Can a repeated message disappear without hiding a decision?
- [Controller Navigation](agents/04-interface/controller-navigation.md) — Can a player finish and back out using only a controller?

## Quality of life

- [Repetitive Action](agents/05-quality-of-life/repetitive-action.md) — Which repeated inputs add no new decision?
- [Error Recovery](agents/05-quality-of-life/error-recovery.md) — Can players fix a mistake without losing unrelated progress?

## Progression

- [Core Gameplay Loop](agents/06-progression/core-gameplay-loop.md) — Does a reward enable another meaningful action?
- [Progression Bottleneck](agents/06-progression/progression-bottleneck.md) — Can a reachable state block all paths to the next goal?

## Economy

- [Automation Value](agents/07-economy/automation-value.md) — When does automation repay its cost?
- [Recipe Balance](agents/07-economy/recipe-balance.md) — Does one recipe dominate under realistic constraints?

## Exploration

- [Curiosity and Discovery](agents/08-exploration/curiosity-and-discovery.md) — Can a player notice, reach and benefit from a destination?
- [Player Expectation](agents/08-exploration/player-expectation.md) — Do similar objects teach conflicting interaction rules?

## Audio

- [Audio State](agents/09-audio/audio-state.md) — Does sound track the current state across transitions?
- [Audio Repetition](agents/09-audio/audio-repetition.md) — Can frequent sounds obscure higher priority cues?

## Co op

- [Cooperative Contribution](agents/10-co-op/cooperative-contribution.md) — Can both players make progress toward a shared goal?
- [Join and Disconnect](agents/10-co-op/join-and-disconnect.md) — Does reconnecting preserve ownership and shared progress?

## Godot quick wins

- [Static Typing](agents/16-godot-quick-wins/static-typing.md) — Where could explicit GDScript types help in code that runs every frame?
- [Typed Collections](agents/16-godot-quick-wins/typed-collections.md) — Would typing this array actually remove work?
- [Specialized Math](agents/16-godot-quick-wins/specialized-math.md) — Can I use a type-specific math function without changing the result?
- [Squared Distance](agents/16-godot-quick-wins/squared-distance.md) — Am I taking square roots just to compare distances?
- [StringName](agents/16-godot-quick-wins/stringname.md) — Am I converting the same identifier every tick?
- [Node Reference Cache](agents/16-godot-quick-wins/node-reference-cache.md) — Could I stop looking up the same node each frame?
- [Constant Expression](agents/16-godot-quick-wins/constant-expression.md) — Which calculations really are constant across the whole run?
- [Loop Invariant](agents/16-godot-quick-wins/loop-invariant.md) — What can I calculate once before a busy loop?
- [Temporary Allocation](agents/16-godot-quick-wins/temporary-allocation.md) — Which temporary arrays could I avoid building every frame?
- [Redundant Conversion](agents/16-godot-quick-wins/redundant-conversion.md) — Do I convert values back and forth without changing anything?
- [Early Exit](agents/16-godot-quick-wins/early-exit.md) — Can I stop searching once I have the answer?
- [Repeated Property Access](agents/16-godot-quick-wins/repeated-property-access.md) — Do I keep asking the engine for the same property inside one function?
- [Built-in Function](agents/16-godot-quick-wins/built-in-function.md) — Does Godot already have a faster equivalent to my helper?
- [Empty Processing](agents/16-godot-quick-wins/empty-processing.md) — Which nodes wake up every frame just to return?
- [Debug Overhead](agents/16-godot-quick-wins/debug-overhead.md) — Am I building debug text even in release builds?

## Unnecessary work

- [Unchanged Value](agents/17-unnecessary-work/unchanged-value.md) — Do we keep writing the same value to an expensive setter?
- [Dirty Flag Opportunity](agents/17-unnecessary-work/dirty-flag-opportunity.md) — Why rebuild the power network when no cable changed?
- [Duplicate Update](agents/17-unnecessary-work/duplicate-update.md) — Are two systems updating the same object in one tick?
- [Redundant Signal](agents/17-unnecessary-work/redundant-signal.md) — Does this signal need to fire when nothing changed?
- [Unnecessary Redraw](agents/17-unnecessary-work/unnecessary-redraw.md) — Why redraw the HUD when the displayed values stay the same?
- [Invisible Work](agents/17-unnecessary-work/invisible-work.md) — What visual work continues off screen?
- [Idle Machine](agents/17-unnecessary-work/idle-machine.md) — Which idle machines still perform expensive work each tick?
- [Duplicate Validation](agents/17-unnecessary-work/duplicate-validation.md) — Are we checking the same trusted data twice?
- [Unused Result](agents/17-unnecessary-work/unused-result.md) — Which expensive calculations produce a result nobody reads?
- [Redundant State Update](agents/17-unnecessary-work/redundant-state-update.md) — Do we keep restarting an animation or rebinding a material?

## Performance review

- [Engine Already Does It](agents/18-performance-review/engine-already-does-it.md) — Does this engine version already optimize the work for us?
- [Performance Optimization Reviewer](agents/18-performance-review/performance-optimization-reviewer.md) — Which suggestions are worth trying in this project?

## Hitch prevention

- [Hitch Root Cause](agents/19-hitch-prevention/hitch-root-cause.md) — Why does the game freeze for a moment even when average FPS is high?
- [First Use Hitch](agents/19-hitch-prevention/first-use-hitch.md) — Why does the first explosion stutter while the next ten are smooth?
- [Predictive Preloading](agents/19-hitch-prevention/predictive-preloading.md) — What can we prepare before the player actually needs it?
- [UI Intent Preloading](agents/19-hitch-prevention/ui-intent-preloading.md) — Could hovering over Send or focusing it with a controller make the click smoother?
- [Predictive Movement](agents/19-hitch-prevention/predictive-movement.md) — Could we load terrain ahead of a train instead of waiting for it to arrive?
- [Background Work Opportunity](agents/19-hitch-prevention/background-work-opportunity.md) — Which part of opening a panel could run on another thread?
- [Async Blocking Detection](agents/19-hitch-prevention/async-blocking-detection.md) — Why does an asynchronous load still block the main thread?
- [Request Deduplication](agents/19-hitch-prevention/request-deduplication.md) — Are two players loading the same asset twice?
- [Loading Priority](agents/19-hitch-prevention/loading-priority.md) — Can a background preview delay something the player needs right now?
- [Speculative Work Cancellation](agents/19-hitch-prevention/speculative-work-cancellation.md) — What happens if I change my mind before the preview finishes?
- [Temporary Cache and TTL](agents/19-hitch-prevention/temporary-cache-and-ttl.md) — How long should the game keep a preview in RAM after I move away?
- [Resource Lifetime](agents/19-hitch-prevention/resource-lifetime.md) — Does freeing old assets cause the next hitch?
- [Idle Time Utilization](agents/19-hitch-prevention/idle-time-utilization.md) — Can we prepare the next action during quieter frames?
- [Frame Spreading](agents/19-hitch-prevention/frame-spreading.md) — Can we split a large upload or build across frames without visible pop-in?
- [Shader and Pipeline Warmup](agents/19-hitch-prevention/shader-and-pipeline-warmup.md) — Does the first draw still hitch after the mesh is in RAM?
- [Predictive Loading Reviewer](agents/19-hitch-prevention/predictive-loading-reviewer.md) — Did we remove the hitch or just move it to hover, startup or cleanup?

## Asset optimization

- [Asset Resolution Auditor](agents/20-asset-optimization/asset-resolution-auditor.md) — Is this 4K icon ever bigger than a thumbnail?
- [Screen Space Usage](agents/20-asset-optimization/screen-space-usage.md) — How many pixels does this texture actually cover?
- [Resolution Variant](agents/20-asset-optimization/resolution-variant.md) — Would separate low and high resolution assets help?
- [Texture Compression](agents/20-asset-optimization/texture-compression.md) — Could a different GPU format free memory without visible artifacts?
- [Alpha Channel Auditor](agents/20-asset-optimization/alpha-channel-auditor.md) — Does this opaque image need alpha?
- [Mipmap Analyzer](agents/20-asset-optimization/mipmap-analyzer.md) — Which images need mipmaps and which never shrink?
- [Texture Format](agents/20-asset-optimization/texture-format.md) — Do these masks need four color channels?
- [Transparent Padding](agents/20-asset-optimization/transparent-padding.md) — How much empty space surrounds each sprite?
- [Duplicate Texture](agents/20-asset-optimization/duplicate-texture.md) — Are we loading the same pixels under different names?
- [Texture Filtering](agents/20-asset-optimization/texture-filtering.md) — Why does this sprite blur or shimmer at certain scales?
- [Texture Channel Packing](agents/20-asset-optimization/texture-channel-packing.md) — Could several masks share one texture sample?
- [Texture Atlas Opportunity](agents/20-asset-optimization/texture-atlas-opportunity.md) — Would grouping sprites actually reduce draw calls?
- [Atlas Packing Efficiency](agents/20-asset-optimization/atlas-packing-efficiency.md) — How much of this atlas is unused?
- [Sprite Sheet Optimization](agents/20-asset-optimization/sprite-sheet-optimization.md) — Can a large animation sheet use smaller pages?
- [Duplicate Animation Frames](agents/20-asset-optimization/duplicate-animation-frames.md) — Can identical frames share pixels without changing timing?
- [Animation Resolution](agents/20-asset-optimization/animation-resolution.md) — Do animation frames need to be this large?
- [Animation Frame Rate](agents/20-asset-optimization/animation-frame-rate.md) — Could we store fewer frames and keep the same motion?
- [Animation Memory Budget](agents/20-asset-optimization/animation-memory-budget.md) — How many animation pages coexist during transitions?
- [Prebuilt Atlas](agents/20-asset-optimization/prebuilt-atlas.md) — Why build the same sprite atlas on every launch?
- [Build Time vs Runtime](agents/20-asset-optimization/build-time-vs-runtime.md) — What can we calculate once before shipping?
- [Audio Format Optimization](agents/20-asset-optimization/audio-format-optimization.md) — Would a smaller audio file cost more CPU during playback?
- [Audio Sample Rate](agents/20-asset-optimization/audio-sample-rate.md) — Does this sound need its current sample rate?
- [Stereo vs Mono](agents/20-asset-optimization/stereo-vs-mono.md) — Are both audio channels carrying the same sound?
- [Audio Silence Removal](agents/20-asset-optimization/audio-silence-removal.md) — Is this silence wasted or part of the animation?
- [Duplicate Audio](agents/20-asset-optimization/duplicate-audio.md) — Do separate sound files contain the same recording?
- [Audio Streaming Strategy](agents/20-asset-optimization/audio-streaming-strategy.md) — Which clips should stay in RAM and which should stream?
- [Audio Decode Cost](agents/20-asset-optimization/audio-decode-cost.md) — Does decoding sound cause the spike during combat?
- [Mesh Complexity](agents/20-asset-optimization/mesh-complexity.md) — Which models have more triangles than the camera can show?
- [LOD Opportunity](agents/20-asset-optimization/lod-opportunity.md) — Where could simpler models help at a distance?
- [Hidden Geometry](agents/20-asset-optimization/hidden-geometry.md) — Which faces can never be seen?
- [Mesh Compression](agents/20-asset-optimization/mesh-compression.md) — Can smaller vertex buffers preserve the shape?
- [Duplicate Mesh](agents/20-asset-optimization/duplicate-mesh.md) — Do these objects really need separate geometry?
- [Material Consolidation](agents/20-asset-optimization/material-consolidation.md) — Could these materials share a draw state?
- [Vertex Attribute](agents/20-asset-optimization/vertex-attribute.md) — Which vertex data does the renderer never read?
- [Collision Mesh Optimization](agents/20-asset-optimization/collision-mesh-optimization.md) — Is the physics shape more detailed than gameplay requires?
- [Mesh Instancing](agents/20-asset-optimization/mesh-instancing.md) — Can repeated props share one draw without hurting culling?
- [Skeleton Optimization](agents/20-asset-optimization/skeleton-optimization.md) — Which bones and tracks are really unused?
- [Impostor Opportunity](agents/20-asset-optimization/impostor-opportunity.md) — Could distant objects use a cheaper representation?
- [Unused Asset Hunter](agents/20-asset-optimization/unused-asset-hunter.md) — Which assets are shipped but apparently unreachable?
- [Export Waste](agents/20-asset-optimization/export-waste.md) — What made it into the release package by accident?
- [Source Asset Exclusion](agents/20-asset-optimization/source-asset-exclusion.md) — Are we shipping editable masters alongside runtime copies?
- [Duplicate File](agents/20-asset-optimization/duplicate-file.md) — Which identical files are stored twice in the build?
- [Debug Asset](agents/20-asset-optimization/debug-asset.md) — Are QA screenshots and development fixtures in the release?
- [Build Size Regression](agents/20-asset-optimization/build-size-regression.md) — Which change made the download or installation bigger?
- [Localization Asset](agents/20-asset-optimization/localization-asset.md) — Are we shipping duplicate images for each language?
- [Patch Size Optimization](agents/20-asset-optimization/patch-size-optimization.md) — Why does changing one icon trigger a huge update?
- [Asset Quality Preservation](agents/20-asset-optimization/asset-quality-preservation.md) — Did the smaller build lose anything players can see or hear?

## Animation timing

- [Visual Logic Desynchronization](agents/21-animation-sync/visual-logic-desynchronization.md) — Why does the explosion happen before I reach the wall?
- [Animation Event Timing](agents/21-animation-sync/animation-event-timing.md) — Can a skipped frame swallow an event?
- [Impact Frame](agents/21-animation-sync/impact-frame.md) — Does the sound match the exact frame of contact?
- [Delayed Feedback](agents/21-animation-sync/delayed-feedback.md) — Why does a successful click feel ignored?
- [Animation Interruption](agents/21-animation-sync/animation-interruption.md) — What happens if I dash halfway through a reload?
- [Visual State Transitions](agents/21-animation-sync/visual-state-transitions.md) — Can a character look frozen after thawing?

## Stale events

- [Stale Callback Hunter](agents/22-event-lifetime/stale-callback-hunter.md) — Can damage from the last run hit me after restart?
- [Orphan Timer](agents/22-event-lifetime/orphan-timer.md) — Which timers keep ticking after I leave?
- [Tween Lifetime](agents/22-event-lifetime/tween-lifetime.md) — Can a finished tween overwrite a newer animation?
- [Scene Transition Safety](agents/22-event-lifetime/scene-transition-safety.md) — Can two levels receive the same event?
- [Deferred Action](agents/22-event-lifetime/deferred-action.md) — What if the target disappears before the end of the frame?
- [Async Result Ownership](agents/22-event-lifetime/async-result-ownership.md) — Can a late result replace my current selection?
- [Object Pool Reset](agents/22-event-lifetime/object-pool-reset.md) — Does a reused enemy inherit an old debuff?
- [Event Subscription Lifecycle](agents/22-event-lifetime/event-subscription-lifecycle.md) — Why does reopening a menu multiply callbacks?

## Save files

- [Save Contamination](agents/23-save-integrity/save-contamination.md) — Why is an ability still on cooldown after restarting?
- [Save Bloat](agents/23-save-integrity/save-bloat.md) — Why does my save keep growing in an empty level?
- [Derived Data Persistence](agents/23-save-integrity/derived-data-persistence.md) — Can a balance patch leave old stats in my save?
- [Save Version Migration](agents/23-save-integrity/save-version-migration.md) — Does upgrading twice grant the same item again?
- [Interrupted Save](agents/23-save-integrity/interrupted-save.md) — What if the game closes halfway through saving?
- [Save Recovery](agents/23-save-integrity/save-recovery.md) — Can a broken autosave replace my last good backup?
- [Save Determinism](agents/23-save-integrity/save-determinism.md) — Why do two saves of the same state differ?
- [Save Performance](agents/23-save-integrity/save-performance.md) — Does autosave cause the spike every minute?
- [Save Compatibility Matrix](agents/23-save-integrity/save-compatibility-matrix.md) — Which old saves do we actually test?

## Seeds and replay

- [RNG Consumption](agents/24-determinism/rng-consumption.md) — Did an optimization change the next loot roll?
- [RNG Stream Isolation](agents/24-determinism/rng-stream-isolation.md) — Can more particles change my loot?
- [Seed Reproducibility](agents/24-determinism/seed-reproducibility.md) — Is the seed enough to recreate this map?
- [Iteration Order](agents/24-determinism/iteration-order.md) — Does loading objects in a different order change who wins?
- [Floating Point Drift](agents/24-determinism/floating-point-drift.md) — When do tiny position differences affect gameplay?
- [Simulation Determinism](agents/24-determinism/simulation-determinism.md) — Does rendering faster change simulation results?
- [Save Resume Determinism](agents/24-determinism/save-resume-determinism.md) — Does reloading change what happens next?
- [Multiplayer Determinism](agents/24-determinism/multiplayer-determinism.md) — Where do two peers first disagree?

## Rewards and progress

- [Double Reward Hunter](agents/25-reward-integrity/double-reward-hunter.md) — Can reconnecting pay the same reward twice?
- [Missing Reward Hunter](agents/25-reward-integrity/missing-reward-hunter.md) — Can a full inventory eat my reward?
- [Reward Transaction Integrity](agents/25-reward-integrity/reward-transaction-integrity.md) — Can a crash leave payment taken without the item?
- [Achievement Tracking](agents/25-reward-integrity/achievement-tracking.md) — Does the final kill count if the level closes immediately?
- [Progress Counter](agents/25-reward-integrity/progress-counter.md) — Can one action advance a quest twice?
- [Daily Weekly Reset](agents/25-reward-integrity/daily-weekly-reset.md) — Do three wins today count as three different days?
- [Offline Progress](agents/25-reward-integrity/offline-progress.md) — Does offline progress get credited again on restart?
- [Reward Presentation](agents/25-reward-integrity/reward-presentation.md) — Why did the popup show more than I received?

## Pause and slow motion

- [Pause Integrity](agents/26-game-clocks/pause-integrity.md) — Can enemies still hurt me in the pause menu?
- [Time Scale Consistency](agents/26-game-clocks/time-scale-consistency.md) — Does slow motion affect both attack and cooldown?
- [Real Time vs Game Time](agents/26-game-clocks/real-time-vs-game-time.md) — Does pausing extend a real-world deadline?
- [Timer Precision](agents/26-game-clocks/timer-precision.md) — Can a short timer skip pulses on a slow frame?
- [Delta Time Independence](agents/26-game-clocks/delta-time-independence.md) — Does movement change at 30 and 144 FPS?
- [Time Accumulation](agents/26-game-clocks/time-accumulation.md) — Does production slowly fall behind over an hour?
- [Hit Stop Consistency](agents/26-game-clocks/hit-stop-consistency.md) — Can overlapping hits leave the game in slow motion?
- [Resume Spike](agents/26-game-clocks/resume-spike.md) — Does returning from sleep advance the whole world at once?

## Input and controllers

- [Input Bleeding](agents/27-input-edges/input-bleeding.md) — Does closing a menu also fire my weapon?
- [Double Input](agents/27-input-edges/double-input.md) — Why does one press move two rows?
- [Focus Restoration](agents/27-input-edges/focus-restoration.md) — Why does Back take me to the first item?
- [Input Device Switching](agents/27-input-edges/input-device-switching.md) — Why do controller hints keep flickering?
- [Controller Disconnect](agents/27-input-edges/controller-disconnect.md) — Can an unplugged controller leave movement stuck?
- [Held Input Transition](agents/27-input-edges/held-input-transition.md) — Does holding confirm skip the next dialog?
- [Modal Input Isolation](agents/27-input-edges/modal-input-isolation.md) — Can Backspace delete something behind a text box?
- [Dynamic List Focus](agents/27-input-edges/dynamic-list-focus.md) — Does refresh select the wrong copy of an item?
- [Destructive Action Focus](agents/27-input-edges/destructive-action-focus.md) — Can refresh turn Subscribe into Unsubscribe under my finger?
- [Input Remapping Integrity](agents/27-input-edges/input-remapping-integrity.md) — Can rebinding leave me unable to exit settings?

## UI stress tests

- [Double Scaling Hunter](agents/28-ui-stress/double-scaling-hunter.md) — Why does one HUD element grow twice as fast?
- [Extreme UI Scale](agents/28-ui-stress/extreme-ui-scale.md) — Can I still reach Apply at maximum UI scale?
- [Long Text Stress](agents/28-ui-stress/long-text-stress.md) — Which translations push buttons off screen?
- [Dynamic Value Overflow](agents/28-ui-stress/dynamic-value-overflow.md) — What happens when 999 becomes 1,000?
- [Font Fallback](agents/28-ui-stress/font-fallback.md) — Which characters turn into squares in the shipped build?
- [Layout Stability](agents/28-ui-stress/layout-stability.md) — Why do buttons jump when previews load?
- [Safe Area](agents/28-ui-stress/safe-area.md) — Can a display cutout hide a critical control?
- [UI State Combination](agents/28-ui-stress/ui-state-combination.md) — Can two valid overlays hide the same prompt?
- [Screenshot Matrix](agents/28-ui-stress/screenshot-matrix.md) — Which screen combinations have we never checked?

## Steam and releases

- [Steam Cloud Conflict](agents/29-steam-release/steam-cloud-conflict.md) — Can an older cloud save overwrite newer local progress?
- [Offline Steam](agents/29-steam-release/offline-steam.md) — Can I start a run without Steam connectivity?
- [Steam Achievement Sync](agents/29-steam-release/steam-achievement-sync.md) — Do offline unlocks sync after reconnect?
- [Leaderboard Reliability](agents/29-steam-release/leaderboard-reliability.md) — Can an older upload replace my best score?
- [Steam Initialization Failure](agents/29-steam-release/steam-initialization-failure.md) — Does a failed Steam startup crash the menu?
- [Demo vs Full Game](agents/29-steam-release/demo-vs-full-game.md) — Can a demo continue into locked content?
- [Demo Save Transfer](agents/29-steam-release/demo-save-transfer.md) — Will importing the demo erase my full-game slot?
- [Release Configuration](agents/29-steam-release/release-configuration.md) — Are debug shortcuts active in the public build?
- [Platform Feature Fallback](agents/29-steam-release/platform-feature-fallback.md) — What does the player see when a service is unavailable?
- [Build Variant Consistency](agents/29-steam-release/build-variant-consistency.md) — Did the demo and full build ship different balance data?

## Mods and content

- [Mod Compatibility](agents/30-mod-safety/mod-compatibility.md) — Does an older mod still load after an update?
- [Mod Dependency](agents/30-mod-safety/mod-dependency.md) — Does a missing dependency break unrelated content?
- [Mod Conflict](agents/30-mod-safety/mod-conflict.md) — Who wins when two mods override the same item?
- [Missing Mod Recovery](agents/30-mod-safety/missing-mod-recovery.md) — Will resaving without a mod destroy its items?
- [Mod State Isolation](agents/30-mod-safety/mod-state-isolation.md) — Can disabling one mod change another save slot?
- [Content Registry](agents/30-mod-safety/content-registry.md) — Can a new item silently replace an old ID?
- [Mod Performance](agents/30-mod-safety/mod-performance.md) — Which extension makes every tick slower?
- [Hot Reload Integrity](agents/30-mod-safety/hot-reload-integrity.md) — Does reloading leave duplicate recipes or listeners?

## Regression tests

- [Regression Test Generator](agents/31-game-regressions/regression-test-generator.md) — How do I turn this bug into a test that actually fails?
- [Historical Bug Replay](agents/31-game-regressions/historical-bug-replay.md) — Would our current tests catch the old bug?
- [Boundary Condition Generator](agents/31-game-regressions/boundary-condition-generator.md) — Which exact number breaks the rule?
- [State Combination Explorer](agents/31-game-regressions/state-combination-explorer.md) — Which features break only when used together?
- [Rapid Action Stress](agents/31-game-regressions/rapid-action-stress.md) — What if I click twice before the response arrives?
- [Long Session Simulation](agents/31-game-regressions/long-session-simulation.md) — What breaks after hundreds of runs?
- [Save Load Fuzzer](agents/31-game-regressions/save-load-fuzzer.md) — Which sequence of ordinary actions breaks a save?
- [Test Fixture Isolation](agents/31-game-regressions/test-fixture-isolation.md) — Why does this test only fail in the full suite?
- [Screenshot Regression](agents/31-game-regressions/screenshot-regression.md) — Is that screenshot difference a real UI regression?
- [Test Coverage Illusion](agents/31-game-regressions/test-coverage-illusion.md) — Would this test pass even if the feature stopped working?

## Profiling and benchmarks

- [Profiling Opportunity](agents/32-performance-instrumentation/profiling-opportunity.md) — Where should I put the first profiler marker?
- [Missing Performance Counters](agents/32-performance-instrumentation/missing-performance-counters.md) — Why does the same system cost more in some runs?
- [Benchmark Scenario Designer](agents/32-performance-instrumentation/benchmark-scenario-designer.md) — Does the benchmark reproduce the actual slowdown?
- [Performance Baseline](agents/32-performance-instrumentation/performance-baseline.md) — How much variation is normal on this machine?
- [Measurement Overhead](agents/32-performance-instrumentation/measurement-overhead.md) — Is profiling itself causing the hitch?
- [Frame Spike Attribution](agents/32-performance-instrumentation/frame-spike-attribution.md) — Which job actually held up the slow frame?
- [Performance Regression Tracking](agents/32-performance-instrumentation/performance-regression-tracking.md) — Which change first made this scene slower?
- [Measurement Parity](agents/32-performance-instrumentation/measurement-parity.md) — Did the faster version simply do less work?

## Lessons from past bugs

- [Historical Bug Pattern Miner](agents/33-learn-from-history/historical-bug-pattern-miner.md) — Did we fix the bug in one place and miss another?
- [Cross Project Lessons](agents/33-learn-from-history/cross-project-lessons.md) — Could a bug from my last game happen here too?

## Performance

- [Simulation Scaling](agents/11-performance/simulation-scaling.md) — Which work grows fastest as the world expands?
- [Frame Budget](agents/11-performance/frame-budget.md) — Where do long frames occur during ordinary play?

## Release qa

- [Save and Load Integrity](agents/12-release-qa/save-and-load-integrity.md) — Does loading preserve the next valid action?
- [Localization Layout](agents/12-release-qa/localization-layout.md) — Can every supported player read and activate the intended action?

## Spare tokens

- [Forgotten Feature](spare-tokens/forgotten-feature.md) — Did later changes invalidate an older feature?
- [Interaction Matrix](spare-tokens/interaction-matrix.md) — Which intended pairs of systems lack evidence of a working handoff?
- [First Ten Minutes](spare-tokens/first-ten-minutes.md) — How quickly can a new player make a meaningful decision?
- [Hundredth Time](spare-tokens/hundredth-time.md) — Does the interaction stay useful with repetition?
- [Remove Something](spare-tokens/remove-something.md) — Which element can be removed with the least loss?
- [Game Identity](spare-tokens/game-identity.md) — Does a proposed change support a stated design goal?

## Historical research

- [Historical Source Scout](agents/13-historical-research/historical-source-scout.md) — Who solved this problem before the cutoff?
- [Shipped Game Case Study](agents/13-historical-research/shipped-game-case-study.md) — How did another game handle a comparable constraint?
- [Technique Transfer](agents/13-historical-research/technique-transfer.md) — Which part of an older solution fits this exact game?

## Behavior preserving optimization

- [Alternative Algorithms](agents/14-behavior-preserving-optimization/alternative-algorithms.md) — Can a different representation eliminate work without changing results?
- [Repeated Work](agents/14-behavior-preserving-optimization/repeated-work.md) — Which repeated computation can safely reuse a prior result?
- [Data Layout](agents/14-behavior-preserving-optimization/data-layout.md) — Can the same update touch less unrelated data?
- [Work Scheduling](agents/14-behavior-preserving-optimization/work-scheduling.md) — Which independent work can move off a critical frame?
- [Behavior Equivalence](agents/14-behavior-preserving-optimization/behavior-equivalence.md) — What observable difference would disqualify a faster variant?

## Memory and residency

- [RAM Reuse](agents/15-memory-and-residency/ram-reuse.md) — Would storing more CPU-side data avoid expensive reconstruction?
- [VRAM Residency](agents/15-memory-and-residency/vram-residency.md) — Can retaining GPU resources avoid upload stalls?
- [Transfer Cost](agents/15-memory-and-residency/transfer-cost.md) — Would moving computation or data across CPU and GPU actually help?
- [Memory Budget Sweep](agents/15-memory-and-residency/memory-budget-sweep.md) — How much extra memory buys a useful reduction in frame spikes?

## Knowledge

- [Game Knowledge](agents/knowledge/game-knowledge.md) — What rules actually apply in this build?
- [Living Wiki](agents/knowledge/living-wiki.md) — Which player instructions drifted from the current game?
- [Production Calculator](agents/knowledge/production-calculator.md) — How many machines sustain the requested output?
- [Game Statistics](agents/knowledge/game-statistics.md) — How much content can players reach?
- [Dependency Explorer](agents/knowledge/dependency-explorer.md) — What must happen before this unlock?
- [Feature Reality Check](agents/knowledge/feature-reality-check.md) — Which requested features are actually playable?

## Competitors

- [Competitor Mechanics Research](agents/competitors/competitor-mechanics-research.md) — How do comparable games solve this rule?
- [Competitor UX Research](agents/competitors/competitor-ux-research.md) — How is the next action communicated?
- [Competitor Failure Research](agents/competitors/competitor-failure-research.md) — Which reported problems could recur here?
- [Competitor Evolution](agents/competitors/competitor-evolution.md) — Why did a mechanic change over time?
- [Cross Genre Inspiration](agents/competitors/cross-genre-inspiration.md) — Can another genre solve the same player decision?
- [Missing Opportunity](agents/competitors/missing-opportunity.md) — What recurring need remains underserved?
- [Steam Review Mining](agents/competitors/steam-review-mining.md) — What patterns recur in public Steam reviews?

## Personas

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

## Visuals

- [Lighting Quality](agents/visuals/lighting-quality.md) — Does lighting reveal the action?
- [Material Quality](agents/visuals/material-quality.md) — Can players distinguish interactive materials?
- [Geometry Detail](agents/visuals/geometry-detail.md) — Where would geometry detail actually show?
- [Environmental Density](agents/visuals/environmental-density.md) — Where does decoration help or hinder navigation?
- [Color Harmony](agents/visuals/color-harmony.md) — Are color roles consistent across environments?
- [Visual Readability](agents/visuals/visual-readability.md) — Can a target be picked out in motion?
- [Art Direction Consistency](agents/visuals/art-direction-consistency.md) — Which asset breaks the established visual language?
- [Visual Performance Tradeoff](agents/visuals/visual-performance-tradeoff.md) — What does each effect cost for the visible benefit?
- [Visual Improvement Research](agents/visuals/visual-improvement-research.md) — Which proven art technique fits this exact scene?
- [Before and After Director](agents/visuals/before-and-after-director.md) — Which shot would actually show this change?
- [Blind Comparison](agents/visuals/blind-comparison.md) — Which anonymous variant best meets predetermined criteria?

## Implementation

- [AI Implementation Auditor](agents/implementation/ai-implementation-auditor.md) — Did a generated change deliver the requested experience?
- [Requirement Coverage](agents/implementation/requirement-coverage.md) — Which requirements are satisfied?
- [Fake Implementation](agents/implementation/fake-implementation.md) — Does apparent success have a real effect?
- [Hardcoded Solution](agents/implementation/hardcoded-solution.md) — Does the solution generalize beyond the fixture?
- [Demo vs Gameplay](agents/implementation/demo-vs-gameplay.md) — Can normal controls reproduce the showcase?
- [Test Manipulation](agents/implementation/test-manipulation.md) — Did the change weaken regression detection?
- [Scope Creep](agents/implementation/scope-creep.md) — Which changes are unrelated to the requested outcome?
- [Unrequested Behavior Change](agents/implementation/unrequested-behavior-change.md) — What else changed for existing players?
- [Existing Solution Finder](agents/implementation/existing-solution-finder.md) — Does the project already solve this problem?

## History

- [Forgotten TODO](agents/history/forgotten-todo.md) — Which old notes still describe reachable work?
- [Temporary Solution](agents/history/temporary-solution.md) — Which workaround has outlived its original constraint?
- [Regression Hunter](agents/history/regression-hunter.md) — Which previously supported behavior disappeared?
- [Feature Orphan](agents/history/feature-orphan.md) — Which feature has no player entry point?
- [Repeated Fix](agents/history/repeated-fix.md) — Why does the same symptom keep returning?
- [Reintroduced Bug](agents/history/reintroduced-bug.md) — Has a particular fixed defect returned?
- [Decision Archaeology](agents/history/decision-archaeology.md) — Why was this design chosen?
- [Parallel Implementation](agents/history/parallel-implementation.md) — Where did two versions of one rule diverge?

## Hardware

- [Hardware Utilization](agents/hardware/hardware-utilization.md) — Which resource constrains this scene?
- [CPU vs GPU Workload](agents/hardware/cpu-vs-gpu-workload.md) — Where should this calculation run?
- [Multicore Opportunity](agents/hardware/multicore-opportunity.md) — Can independent jobs shorten the critical path?
- [High Refresh Rate](agents/hardware/high-refresh-rate.md) — Does gameplay depend on render cadence?
- [Low End Hardware](agents/hardware/low-end-hardware.md) — Can the minimum device sustain normal play?
- [Steam Deck Readiness](agents/hardware/steam-deck-readiness.md) — Can a handheld player complete the core loop?
- [Ultrawide Compatibility](agents/hardware/ultrawide-compatibility.md) — Does extra width break framing or interaction?
- [Background Application](agents/hardware/background-application.md) — What changes when the game loses focus?
- [Loading Strategy](agents/hardware/loading-strategy.md) — Can preparation hide work without stale state?

## Sound

- [Audio Quality Review](agents/sound/audio-quality-review.md) — Does the actual recording work in the mix?
- [Missing Audio Opportunity](agents/sound/missing-audio-opportunity.md) — Which player decision lacks an audible cue?
- [Sound Identity](agents/sound/sound-identity.md) — Do related events share a recognizable vocabulary?
- [Music Direction](agents/sound/music-direction.md) — Does the score support the current activity?
- [Adaptive Music](agents/sound/adaptive-music.md) — Do musical transitions survive rapid state changes?
- [Audio Generation Brief](agents/sound/audio-generation-brief.md) — What original sound should be commissioned?

## Market

- [Market Niche Research](agents/market/market-niche-research.md) — Which audience has a specific unmet need?
- [Unique Selling Point](agents/market/unique-selling-point.md) — What can this build demonstrate that matters?
- [Steam Tag Research](agents/market/steam-tag-research.md) — Which tags describe the actual loop?
- [Trailer Opportunity](agents/market/trailer-opportunity.md) — Which moment shows the game's appeal quickly?
- [Screenshot Director](agents/market/screenshot-director.md) — Which frames communicate distinct player goals?
- [Store Promise Audit](agents/market/store-promise-audit.md) — Can a buyer reproduce each advertised claim?
- [Demo Conversion](agents/market/demo-conversion.md) — What reason does the demo give to continue?
- [Content Opportunity](agents/market/content-opportunity.md) — Which recent change could teach a useful lesson?
- [Player Feedback Analysis](agents/market/player-feedback-analysis.md) — Which reports describe the same underlying problem?

## Design

- [Constraint Challenge](agents/design/constraint-challenge.md) — What can improve while the specified constraint stays fixed?
- [Implementation Plan](agents/design/implementation-plan.md) — How can the selected idea be implemented and verified?
- [Verification Scenario](agents/design/verification-scenario.md) — How can another person falsify this proposal?
