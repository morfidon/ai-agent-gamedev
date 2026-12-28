# Godot review notes

Start with project.godot, the main scene and relevant autoloads. Follow the instantiated scene through inherited overrides, exported resources, connected signals and runtime connections. Check the project's engine version before interpreting APIs.

- Input: trace the Input Map through GUI focus, event consumption and gameplay handlers. A scripted call to a handler covers only the downstream logic.
- Timing: separate physics ticks from rendered frames. Check pause modes, signal order, deferred calls and what survives a scene change.
- Presentation: inspect AnimationPlayer tracks, state transitions, audio buses and visibility overrides. Verify the actual rendered state with a capture.
- Performance: compare identical camera paths, seeds and entity counts. A headless simulation can measure simulation cost but cannot establish GPU frame time.

For a blocked conveyor, trace the inventory return value, the belt update and the view refresh. Then compare a full and partially full destination. Use [System Interaction](../agents/01-gameplay-completeness/system-interaction.md).
