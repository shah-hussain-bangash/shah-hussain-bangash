# An agent timed out after calling a tool. Should it retry?

An AI workflow may submit an approved action to an external system and then lose the response. The destination might already have done the work. Repeating the call at that point can duplicate a lead, purchase request, or update.

NEXUS AI Control binds the approval to the exact request and destination. It persists an uncertain outcome after a timeout and waits for authoritative reconciliation. The reviewer or operator can then see the original intent, the scope of its authorization, and the evidence that supports the next action.

This design adds persistent execution state and someone must own unresolved operations. The payoff is that an ambiguous result remains visible. If a destination provides a trustworthy idempotency mechanism and a reliable status lookup, the operator can consider bounded replay using the original key and evidence. If the destination cannot provide that evidence, the uncertainty remains a case for follow-up.

The merged NEXUS local-pilot integration passed ten required hosted CI jobs. They covered the browser review flow, PostgreSQL, policy checks and containers. These runs demonstrate the recorded integration scope. A hosted pilot with an approved destination would add evidence about reconciliation time and duplicate effects.

[NEXUS architecture case study](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/case-study/NEXUS_AI_CONTROL_CASE_STUDY.md) · [Merged pilot verification](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/111)
