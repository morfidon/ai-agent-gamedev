## Scored example

Synthetic diagnostic example. The score belongs to the evidence below. Recalculate for your own case.

```text
A1 — Partial unload loses cargo (traced bug)
Fixture v1, unload:4 — the rule requires conservation. receive(3) returns 1
with one free slot, then cargo is set to zero. Two crates disappear.
Reproduce: 1. Load three. 2. Leave one slot. 3. Unload and count both stores.
Control: free slots 0 and 3 preserve all crates. The receiver permits partial loads.
Confidence 100%: C1 exact assignment, C2 conservation rule, C3 complete trace,
C4 atomic-only transfer ruled out. No runtime test performed.
Major: blocks deliveries, no in-game refund. I=3, F=2 (estimated occasional
partial loads), E=1 (local debit), R=2 (shared inventory). C=4. Priority 73/100.
Proposal: 1. Read the accepted count. 2. Debit that count once in unload.
3. Keep the remainder aboard for retry. Check other callers for double debits.
Solution confidence 25%: S1 explains the fix. S2–S4 still unchecked.
Unrun: test 0–3 slots plus retries. Require three total, exactly one transfer
per accepted crate. The old partial case must fail. Revert on duplicate grants.
```

## Same evidence, different claims

- The fixture demonstrates a quantity mismatch. The frequency estimate is a planning assumption, not measured player behavior.
- If the receiver contract is unknown, mark the bug unverified. If partial loads cannot occur, withdraw it.
- A successful test of one remedy does not settle the risk to other callers. Record which controls passed before updating S2–S4.
