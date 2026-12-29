# Review report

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

See the [scoring rules](../PROTOCOL.md#confidence-scoring).
