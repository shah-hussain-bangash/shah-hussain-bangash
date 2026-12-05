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

Start the [CPU demo](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/feb8dde862610480db1258a26803deb94887e5c8/README.md#run-the-cpu-demo) before the interview, then open `/portfolio/`. Use **Start guided demo**. Keep the archived workstation report open in a second tab for the hardware discussion.

| Time | Show or explain |
| --- | --- |
| 0:00–0:45 | Describe serving bilingual requests behind a release gateway. Identify the current demo as synthetic CPU fixtures. |
| 0:45–1:45 | Start the guided rehearsal and expand **English and Arabic probes**. Show that both sample responses matched and point out the request IDs. |
| 1:45–2:45 | Expand **Block a regression**. The regressed revision completed every request and matched 12/12 English and 11/12 Arabic cases. Explain why the configured per-language quality gate withheld promotion. |
| 2:45–4:00 | Expand **Promote a passing release**. The passing revision matched 12/12 in each language and remained active as `next` after a gateway restart. Click **View audit trail** and show that rollback restored `stable`. The generations record validation, promotion and rollback. |
| 4:00–5:00 | Use the separate RTX 3080 report to discuss load and quality. The workstation completed 80/80 synthetic streaming probes across two load profiles. The procurement challenge scored 13/18 exact matches. Explain how you would measure capacity, failure recovery and attributable serving cost before a staging release. |

The browser rehearsal was run on 5 December 2026 from [the tested source revision](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/tree/feb8dde862610480db1258a26803deb94887e5c8). It verified both probes, the blocked Arabic regression, persistence after restart, rollback and the **Download run evidence** control. The workstation candidate’s new accuracy replay remains open.

[Architecture case study](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/feb8dde862610480db1258a26803deb94887e5c8/docs/CASE-STUDY.md) · [RTX 3080 workstation report](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/feb8dde862610480db1258a26803deb94887e5c8/docs/RTX3080-WORKSTATION-REHEARSAL.md)
