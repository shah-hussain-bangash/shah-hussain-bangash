# Enterprise AI delivery and architecture evidence

Shah Hussain Bangash · Dubai, UAE

## Zenith Enterprise AI Workspace

**Business problem.** A workspace that launches independent applications needs to show whether a service responds, whether it requires authentication, and where users should sign in. A misleading health indicator can hide access and integration problems.

**Decision I owned.** I built a server-side connection layer to validate configured endpoints. Users enter each application through its native sign-in. The bounded readiness checks leave browser credentials at the application boundary.

**Evidence.** Four observed response types produce distinct outcomes: expected health JSON, authentication required, blocked redirect, and invalid health response. The published verification reran **14 integration tests with zero failures** on controlled fixtures and records a fresh installation, type check, build and HTTP smoke test.

**Workplace measurement plan.** User adoption, support time and live operational metrics are pending. For the first internal pilot, use comparable baseline and pilot windows and export aggregate totals from approved sources.

| Measure | How to report it |
| --- | --- |
| Adoption and volume | Distinct active operators and completed sessions or queries per window. Record the dates and count failed attempts separately. |
| Connection triage | Median and p95 time from the start of a connection issue to correct routing. Report sample sizes and use the same issue categories in both windows. |
| AI latency and cost | Gateway p95 for successful queries, failure count, and attributable model and platform cost per completed query. State currency, included cost categories and reporting window. |
| Time saved | Compare active operator time for matched tasks. Report the observed sample total and per-task difference. Label any monthly projection as an estimate. |

Record the deployed revision and the workflow I owned alongside the results. Keep raw logs, prompts, transcripts and operator identifiers in the approved workspace. Publish only aggregates cleared for external sharing. The [pilot measurement guide and calculator](ZENITH_PILOT_MEASUREMENT.md) define the input and evidence review.

[Architecture and verification](https://github.com/shah-hussain-bangash/enterprise-ai-production-systems/blob/main/docs/case-study/ZENITH_ENTERPRISE_AI_WORKSPACE_CASE_STUDY.md) · [Zenith website delivery case studies](https://github.com/shah-hussain-bangash/zenith-group-web-development-portfolio#featured-case-studies)

## NAWA. Keep extracted values traceable

**Decision.** Keep the source and its version attached to a draft, use deterministic checks for financial values, and route uncertain evidence to an independent reviewer. The reviewer retains the final decision.

**Trade-off to explain.** Requiring literal evidence reduces the number of prefilled fields and can add review effort. In an 18-document synthetic model replay, the evidence gate retained **26 of 63** exact candidate citations and improved missing-field handling from **0 of 9 to 9 of 9**. Its standalone multi-page regression suite and original unit tests passed **15 tests**. The public local portal benchmark measures a separate deterministic workflow that offered **63 of 72** source-backed field suggestions across 12 synthetic text quotations.

**Operational evidence.** Five loopback trials verified worker replacement and retained source, approval and audit evidence. The recorded median from launching the replacement worker to observing a ready response was **536.91 ms**. The production-mode browser rehearsal used local HTTPS, Keycloak and disposable PostgreSQL. Hosted staging and real-tenant acceptance remain open.

[Workflow benchmark](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/main/docs/07-case-study/NAWA_WORKFLOW_AND_RECOVERY_BENCHMARK.md) · [Browser rehearsal](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/main/docs/07-case-study/NAWA_PRODUCTION_MODE_REHEARSAL.md) · [Evidence-gate results and reproduction](https://github.com/shah-hussain-bangash/prompt-engineering/blob/main/case-studies/nawa-quotation-evaluation/EVIDENCE_GUARD_20261201.md)

## NEXUS. Preserve review authority after timeouts

**Decision.** Bind approval to the exact request and destination. If an external action times out with an uncertain outcome, persist that uncertainty for reconciliation before deciding whether execution can be retried.

**Trade-off to explain.** Direct execution shortens the successful path. Durable intent, explicit review, and reconciliation add state and operational ownership. They also let operators determine what happened when the expected response is missing.

**Verification.** The merged local-pilot integration recorded **10 successful required GitHub CI jobs**. These cover the compatibility matrix, Chromium review flow, PostgreSQL, OPA and container checks. The disposable Docker recovery workflow also passed. This establishes the tested integration scope.

[Architecture case study](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/case-study/NEXUS_AI_CONTROL_CASE_STUDY.md) · [Merged integration and CI evidence](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/111)

## Evidence for an approved pilot

| Question | Evidence to retain |
| --- | --- |
| Does it reduce reviewer effort? | Pair manual and assisted reviews. Record completion, active review time, correction count and final field errors. Sample source verification and report it separately. |
| Does it work in the target cloud environment? | Record deployment revision, identity and access checks, latency, errors, cost per document, and the result of a timed restore or rollback. Use redacted operational receipts. |
| Does it handle bilingual evidence reliably? | Freeze a fresh approved English, Arabic and mixed-language evaluation set. Report exact fields, source citations, missing-field handling and review rates by language and layout. |
| What did I own? | Record the alternatives I assessed, the decision I made, the teams I worked with, and the measured result after rollout. |

The timed-review scorer was checked using fabricated rows for three started pairs, two complete pairs and one incomplete pair. It reported the task-order split, excluded the incomplete pair from matched timing metrics, and omitted identifiers. This verifies the scoring path. Pilot observations and workplace impact measurements are pending. Keep participant-level rows and source documents in the approved workspace and publish authorized aggregates.

[Timed review protocol and scorer](https://github.com/shah-hussain-bangash/nawa-document-intelligence/blob/main/docs/07-case-study/timed-review-study/README.md)
