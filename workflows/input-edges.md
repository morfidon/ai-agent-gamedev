# What breaks when I use a controller or switch menus quickly?

Trace physical event, action mapping, focus owner and final command across frames.

Read the [protocol](../PROTOCOL.md). Keep the review read-only. Use disposable fixtures for proposed tests. Skip unavailable features. Distinguish observed results from test designs.

1. [Input Bleeding](../agents/27-input-edges/input-bleeding.md) — Does closing a menu also fire my weapon?
2. [Double Input](../agents/27-input-edges/double-input.md) — Why does one press move two rows?
3. [Focus Restoration](../agents/27-input-edges/focus-restoration.md) — Why does Back take me to the first item?
4. [Input Device Switching](../agents/27-input-edges/input-device-switching.md) — Why do controller hints keep flickering?
5. [Controller Disconnect](../agents/27-input-edges/controller-disconnect.md) — Can an unplugged controller leave movement stuck?
6. [Held Input Transition](../agents/27-input-edges/held-input-transition.md) — Does holding confirm skip the next dialog?
7. [Modal Input Isolation](../agents/27-input-edges/modal-input-isolation.md) — Can Backspace delete something behind a text box?
8. [Dynamic List Focus](../agents/27-input-edges/dynamic-list-focus.md) — Does refresh select the wrong copy of an item?
9. [Destructive Action Focus](../agents/27-input-edges/destructive-action-focus.md) — Can refresh turn Subscribe into Unsubscribe under my finger?
10. [Input Remapping Integrity](../agents/27-input-edges/input-remapping-integrity.md) — Can rebinding leave me unable to exit settings?

Merge findings by trigger and violated rule. Return evidence, numbered reproduction and repair steps, a regression assertion, confidence for problem and solution, and rollback. If nothing survives, report coverage and the next decisive test.

`python3 review.py input-edges --mode deep`
