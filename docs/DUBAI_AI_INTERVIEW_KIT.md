# Senior AI engineering interview kit

Shah Hussain Bangash · UAE  
Senior AI Engineer · Enterprise GenAI & Governed Agents

Use one story that matches the role, then open its evidence. Explain your personal contribution, a design trade-off, what was actually tested and the next acceptance gap. Do not describe simulated reviewer actions as participant results.

## Opening introduction

“I build Arabic–English document AI, supporting APIs and governed workflows. At Zenith Group, my work includes Azure OpenAI and Azure AI Search assistants and application integrations. My public portfolio shows how I evaluate source-grounded extraction, control consequential actions and verify serving and recovery behavior.”

Use actual employment dates and official titles from confirmed records. Keep broader software/digital experience separate from years specifically delivering GenAI. The [public resume summary](SENIOR_AI_ENGINEER_CV.md) is an evidence guide, not a verified employment record.

## NAWA: improve extraction without inventing missing values

**Problem:** bidirectional formatting marks disrupted extraction from Arabic and mixed-language quotations.

**Decision:** normalize boundary marks for parsing while retaining the original source, page and version for review. Withhold unresolved fields rather than calculate or invent a replacement.

**Observed result:** on ten frozen synthetic inputs—nine valid documents and one malformed file—exact matches increased from 33 to 43 across 54 field slots. The candidate emitted zero incorrect values and abstained on all 11 intentionally unresolved slots. The malformed file was rejected.

**Boundary:** the 43 supported values and 11 unresolved slots are not 54 extracted values. This is a deterministic text/digital-PDF evaluation, separate from OCR, local model experiments and human-review impact.

[Public evaluation and reproduction](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/bilingual-quotation-evaluation.md) · [Reviewer pilot protocol](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/quotation-review-pilot.md)

## NEXUS: preserve authority and reconcile uncertainty

**Problem:** a business action can commit even when the caller loses its response. Queued authority can also become stale.

**Decision:** bind approval to the exact proposal, retain operation identity and reconcile the original receipt rather than blindly replaying. Recheck applicable tool contracts and reviewer access before dispatch.

**Observed evidence:** the published recovery drill records one simulated purchase without replay after a lost response. Separate dispatch design and verification cover stale authority.

**Boundary:** a controlled connector rehearsal is not live business adoption or a universal exactly-once guarantee.

[Recovery drill](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/PROCUREMENT_RECOVERY_DEMO.md) · [Dispatch architecture](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/ADR-DISPATCH-REVALIDATION.md)

## Private GPU: separate serving reliability from answer quality

**Problem:** a service can respond reliably while a model still fails a task-quality gate.

**Decision:** maintain separate quality and operational evidence; require observed inference after a restart rather than relying only on gateway readiness.

**Observed result:** the pinned RTX 3080 report records 80/80 synthetic streaming probes across two load profiles and one 40.949-second observed recovery. The separate bilingual challenge scored 13/18 and missed its quality gate.

**Boundary:** recovery includes operator restart and polling delay. CPU fixture checks, local GPU measurements and bilingual task quality are separate scopes. Cost was not measured.

[Pinned workstation report](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/c145f1ebe37da2f8f8274fec49ba32453f67fdd0/docs/RTX3080-WORKSTATION-REHEARSAL.md)

## Aviation: evaluate a model on later data

**Problem:** flight-delay modeling needs a meaningful baseline and evaluation beyond the training period.

**Decision:** use January–March for training, April for selection and May for held-out testing. Compare histogram gradient boosting with a constant-prior predictor.

**Observed result:** the documented experiment trained on 1,611,046 eligible flights and tested on 597,574 May flights. May ROC-AUC was 0.6506 and log loss about 4.53% lower than the prior comparator.

**Boundary:** ROC-AUC is not accuracy. False alerts and calibration remain important limitations. Research checks passed; operational airline approval remains false.

[Protocol, results and limitations](https://github.com/shah-hussain-bangash/aviation-intelligence-nexus/blob/main/docs/DELAY_V2.md)

## Choose evidence for the vacancy

| Role | Lead with | Prepare to explain |
| --- | --- | --- |
| Senior AI / GenAI Engineer | NAWA and NEXUS | Retrieval, evaluation, evidence, authorization and application behavior. |
| Applied ML Engineer | Aviation and IndustrialAI | Chronological splits, baselines, calibration, false alerts and synthetic versus real data. |
| AI Platform / MLOps Engineer | Private GPU and n8n recovery | Admission control, streaming, release gates, unknown outcomes and restore boundaries. |
| AI Integration Engineer | n8n and NEXUS | Exact-draft binding, destination receipts, duplicate prevention and reconciliation. |
| Lead / Architect | One complete journey plus decision records | Alternatives, ownership, cost, operating constraints and real mentoring or adoption you can substantiate. |

## Five-minute demonstration structure

1. Identify the user and business problem.
2. Show one complete journey with the tested revision and environment.
3. Explain one architectural trade-off.
4. Show a failure and its handling.
5. State the measured result and remaining acceptance.

Use the [project walkthroughs](FLAGSHIP_INTERVIEW_WALKTHROUGHS.md) and [validation status](PORTFOLIO_VALIDATION_STATUS.md) for detailed scripts and scope. If services are unavailable, use recorded evidence and say so. Never imply a fresh run.

## Before an application

Confirm employment and education details, select two relevant project links, check mandatory job requirements and tailor the resume. Keep applications and recruiter correspondence private. No application or message is sent by this document.
