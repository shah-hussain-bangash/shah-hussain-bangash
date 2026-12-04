# Five-minute Senior AI Engineer walkthroughs

Use the recorded evidence when a live demo is unavailable. State the tested environment at the start and distinguish your implementation decisions from the work remaining before a rollout.

## NAWA Document Intelligence

| Time | Show or explain |
| --- | --- |
| 0:00–0:45 | Explain why a procurement reviewer needs to trace extracted prices, quantities and dates back to the original Arabic or English quotation. |
| 0:45–1:45 | Open the public walkthrough. Trace one quotation from upload to extraction and comparison, then show its source evidence. |
| 1:45–2:45 | Show an uncertain field and the independent reviewer decision. Explain the choice to favor source traceability when accepting a prefill suggestion. |
| 2:45–4:00 | Walk through the synthetic benchmark and worker-recovery evidence. Explain what the benchmark counted and what survived replacement. |
| 4:00–5:00 | Describe how to measure field accuracy and active review time in an approved pilot. Close with the difference between synthetic scope and observed reviewer impact. |

[Demo and evidence](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio) · [Source-grounding trade-off](TECHNICAL_NOTE_DOCUMENT_EVIDENCE.md)

## NEXUS AI Control

| Time | Show or explain |
| --- | --- |
| 0:00–0:45 | Frame the problem of granting an AI workflow authority to act on a business system. |
| 0:45–1:45 | Follow a request from proposed tool call to the reviewer screen. Point out the target and the exact approved intent. |
| 1:45–2:45 | Show what happens if the destination times out after making an external call. Explain why the workflow records an unknown outcome and waits for reconciliation. |
| 2:45–4:00 | Open the case study. Connect the design to policy, database, and browser verification and explain the cost of retaining execution state. |
| 4:00–5:00 | Describe what a hosted pilot would test with independent approvals and a real destination. End with what you implemented and what remains unverified. |

[Architecture case study](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/case-study/NEXUS_AI_CONTROL_CASE_STUDY.md) · [Timeout and reconciliation trade-off](TECHNICAL_NOTE_GOVERNED_RETRIES.md)

## Private GPU Inference & Reliability Platform

| Time | Show or explain |
| --- | --- |
| 0:00–0:45 | Describe the decision between private and managed serving for Arabic and English requests. Identify the CPU fixtures used in this demo. |
| 0:45–1:45 | Open Operations and show an active revision, request metrics, and incident evidence. |
| 1:45–2:45 | Show a ready candidate that failed the Arabic quality gate. Explain why the release decision requires both operational readiness and a language-specific quality check. |
| 2:45–4:00 | Show promotion, rollback, and the archived upstream-stall drill. Explain what a failed streaming request reports and why removing a serving endpoint can have a reliability cost. |
| 4:00–5:00 | State what a sanctioned NVIDIA run would measure. Cover latency by load, memory, failover, and attributable serving cost. |

[Architecture case study](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/main/docs/CASE-STUDY.md) · [CPU demo](https://github.com/shah-hussain-bangash/private-gpu-inference-platform#run-the-cpu-demo)
