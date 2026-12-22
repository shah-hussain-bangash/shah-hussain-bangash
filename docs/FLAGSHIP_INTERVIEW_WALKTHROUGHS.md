# Five-minute Senior AI Engineer walkthroughs

Use the recorded evidence when a live demo is unavailable. State the tested environment at the start and distinguish your implementation decisions from the work remaining before a rollout.

## NAWA Document Intelligence

| Time | Show or explain |
| --- | --- |
| 0:00–0:45 | Explain why a procurement reviewer needs to trace extracted prices, quantities and dates back to the original Arabic or English quotation. |
| 0:45–1:45 | Open the public walkthrough. Trace one quotation from upload to extraction and comparison, then show its source evidence. |
| 1:45–2:45 | Show an uncertain field and the reviewer workflow. Identify any simulated role explicitly; an implemented approval screen is not proof of independent participant acceptance. |
| 2:45–4:00 | Show the 10-file bilingual synthetic evaluation: 33 → 43 exact matches across 54 slots, zero incorrect candidate values and 11 intentionally unresolved slots. Keep the older quotation milestone and scanned evaluations separate. |
| 4:00–5:00 | Describe how to measure field accuracy and active review time in an approved pilot. Close with the difference between synthetic scope and observed reviewer impact. |

[Demo and evidence](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio) · [Selected bilingual benchmark](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/bilingual-quotation-evaluation.md) · [Source-grounding trade-off](TECHNICAL_NOTE_DOCUMENT_EVIDENCE.md)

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
| 4:00–5:00 | Show the recorded RTX 3080 report separately from the CPU demo: 80/80 synthetic streaming probes and one 40.949-second observed recovery. Explain the separate failed bilingual quality gate and the need for fresh comparable validation. |

[Architecture case study](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/main/docs/CASE-STUDY.md) · [Pinned GPU report](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/c145f1ebe37da2f8f8274fec49ba32453f67fdd0/docs/RTX3080-WORKSTATION-REHEARSAL.md) · [CPU demo](https://github.com/shah-hussain-bangash/private-gpu-inference-platform#run-the-cpu-demo)

## n8n · Enquiry, CRM, approval and recovery

Use the recorded rehearsal if the disposable local services are not running. Start by saying that the CRM and SMTP inbox are real test services, the inputs and reviewer identities are synthetic, and the company WordPress site is not connected.

| Time | Show or explain |
| --- | --- |
| 0:00–0:40 | Frame the problem: a business enquiry must retain its data and must not be blindly resent after an uncertain response. Identify the local/CI environment. |
| 0:40–1:30 | Trace the six mapped Elementor fields through the local JSON bridge to the native Odoo record. Show phone-prefix retention, exact AED budget and Arabic area text. This is not a live WordPress submission. |
| 1:30–2:20 | Show the request ledger: same-key replay returns the saved result, altered data conflicts, and an unresolved email identity remains held. Explain the single-host coordination boundary and direct-webhook bypass. |
| 2:20–3:15 | Open the draft fingerprint and approval evidence. Explain request/CRM/draft/recipient binding, expiry and one-time claims. Show the independently inspected Mailpit capture. State that the reviewer was simulated and the inbox had no external relay. |
| 3:15–4:10 | Show the deliberately lost acknowledgement after SMTP acceptance. An independent inbox read finds the message, but the ledger stays unknown and replay is blocked. Explain why API acceptance, recipient delivery and reconciliation are different observations. |
| 4:10–4:45 | Show the merged backup/restore tests. A restored snapshot stays quarantined because it can omit remote work completed after the backup. No automatic release or production recovery objective is claimed. |
| 4:45–5:00 | Close with the remaining acceptance: authenticated independent reviewer, authorized staging form, actual provider/test-recipient receipt and owner-led recovery. Live deployment remains pending. |

[Recorded case study](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/0eb84c99b19f2c2f2d79a05acc0da7cd83496b4f/docs/REAL_ESTATE_LEAD_CASE_STUDY.md) · [Approval and SMTP rehearsal](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/0eb84c99b19f2c2f2d79a05acc0da7cd83496b4f/examples/website-enquiry/APPROVAL-REHEARSAL.md) · [Merged recovery guide](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/0eb84c99b19f2c2f2d79a05acc0da7cd83496b4f/docs/LEDGER-BACKUP-RESTORE.md) · [Hosted 34-test and CRM check](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/actions/runs/49995166916)

**Interview boundaries:** Do not describe this as customer adoption, measured time/cost savings, a real human approval, external email delivery or a distributed exactly-once guarantee. The 34 tests include seven local recovery tests and 27 existing enquiry/approval tests; they are not 34 production deployments or 34 business-impact measurements.
