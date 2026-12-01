# AI engineering and architecture interview guide

Shah Hussain Bangash · Dubai, UAE

I build Arabic–English document AI and governed agent workflows. The cases below show how I connect model outputs to evidence, review, and operational recovery.

| Interview | Lead with | Follow with |
| --- | --- | --- |
| Banking or enterprise AI | NAWA Document Intelligence for bilingual intake, source evidence, independent review, and recovery | NEXUS AI Control for governed actions. FinAgent Enterprise for evidence-linked investigations. |
| Airline or analytics engineering | Aviation Intelligence Nexus for data lineage, temporal evaluation, and operational trade-offs | DataNexus AI Enterprise for data reconciliation and reporting assurance. |

## Banking and enterprise AI

| Project | What to show | Result you can cite |
| --- | --- | --- |
| NAWA Document Intelligence | Show the Arabic upload, the pinned source version, the analyst’s denied approval, and the separate reviewer’s decision. Explain what the replacement worker had to recover. | The queued job became ready **695 ms** after worker launch in one local Keycloak and PostgreSQL rehearsal. A fresh API instance retained the approval, source version, and audit history. [Rehearsal and reproduction steps](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/main/docs/07-case-study/AUTHENTICATED_PORTAL_RECOVERY_REHEARSAL.md) |
| NEXUS AI Control | Walk through the policy and approval boundary. Explain how the system records a timeout as an uncertain outcome for reconciliation and binds approval to the original request and destination. | Ten required hosted CI jobs passed for the merged local-pilot integration. [Architecture case study](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/case-study/NEXUS_AI_CONTROL_CASE_STUDY.md) · [Merged integration and test results](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/111) |
| FinAgent Enterprise | Open a synthetic AML case. Show how the reviewer can inspect the evidence snapshot and distinguish findings from unanswered questions. | Five hosted CI jobs succeeded on the tested revision. [Pinned walkthrough](https://github.com/shah-hussain-bangash/finagent-enterprise/blob/6c0bb8714e8f4abe991712692b01cffbd32bb73f/docs/workspace-demo-walkthrough.md) · [CI run](https://github.com/shah-hussain-bangash/finagent-enterprise/actions/runs/44917079385) |

**90-second walkthrough.** Spend 15 seconds on the risk of acting on an unsupported extracted value, 30 seconds on evidence and reviewer separation, 30 seconds on recovery and the audit trail, and 15 seconds on what remains before an institutional pilot. The rehearsal used synthetic documents and disposable infrastructure. The recovery figure is one observation.

## Aviation and data engineering

| Project | What to show | Result you can cite |
| --- | --- | --- |
| Aviation Intelligence Nexus | Explain why the audit runs month by month and why threshold selection used April before the May holdout. Show the precision and recall trade-off. | **2,835,101** historical US domestic flight rows audited. On **597,574** eligible May arrivals, the delay model had **0.6506 ROC-AUC**, **30.22% precision**, and **74.21% recall** at the demo threshold. [75-second overview and evidence](https://github.com/shah-hussain-bangash/aviation-intelligence-nexus/blob/main/docs/case-study/AVIATION_INTELLIGENCE_NEXUS_SUMMARY.md) · [Delay method and results](https://github.com/shah-hussain-bangash/aviation-intelligence-nexus/blob/main/docs/DELAY_V2.md) |
| DataNexus AI Enterprise | Trace January 2024 taxi data through accepted and quarantined rows to the Power BI reporting snapshot. Explain why 17 accepted rows were outside the reporting period. | The local integrity record shows **9 of 9 checks passed**. **2,926,979** accepted trips matched the January pickup window. [Data-quality evidence](https://github.com/shah-hussain-bangash/DataNexus-AI-Enterprise#power-bi-data-analysis-report) · [Power BI project](https://github.com/shah-hussain-bangash/DataNexus-AI-Enterprise/tree/main/dashboards/powerbi) |

**90-second walkthrough.** Spend 20 seconds on lineage, 35 seconds on temporal validation and the false-alert trade-off, 20 seconds on data reconciliation, and 15 seconds on the conditions for an airline pilot. The delay results use historical US data. A UAE deployment would need a local baseline, an agreed alert budget, and prospective evaluation.

## Architecture decisions and workplace delivery

Use the [delivery evidence brief](ENTERPRISE_AI_DELIVERY_EVIDENCE.md) to prepare the Zenith integration decision and the NAWA and NEXUS trade-offs. State the environment, the evidence you checked, and the next measurement you would require before rollout.

## Questions to prepare for

- Where can a model propose an action, and where does the application enforce authority?
- How do you prove an approval still refers to the original source version after a retry?
- Which metric improved, what did it cost in failed cases or reviewer time, and what evidence would justify rollout?

[Public test evidence index](https://github.com/shah-hussain-bangash/ai-testing-prompts#verified-test-evidence) · [GitHub profile](https://github.com/shah-hussain-bangash)
