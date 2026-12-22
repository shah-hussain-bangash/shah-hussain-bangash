# Dubai senior AI engineering interview kit

**Shah Hussain Bangash | Dubai, UAE**  
Senior AI Engineer · Bilingual document AI · Governed agents · Private model serving

## Three short interview stories

- **NAWA · Field accuracy and human review.** “Bidirectional formatting marks were breaking quotation extraction. I normalized them before parsing and kept the original page and excerpt for review. On ten synthetic files, exact matches rose from 33 to 43 of 54 field slots. The extractor left all 11 slots without source evidence blank, and valid drafts still required review.” [Evaluation](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/bilingual-quotation-evaluation.md)
- **NEXUS · Recovering after a lost response.** “A simulated purchase committed, but the response was lost. I reconciled the original operation using its stored receipt after reopening the reference store. The rehearsal recorded exactly one purchase and no replay.” [Recovery drill](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/PROCUREMENT_RECOVERY_DEMO.md)
- **Private GPU · Release gates and rollback.** “I blocked a regressing model release and verified rollback in an isolated CI workflow. In a separate RTX 3080 workstation run, two load profiles matched all 80 expected synthetic streaming responses. I use the first result to explain release controls and the second to explain observed serving behavior.” [Release checks](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/actions/runs/47135650754) · [Workstation evidence](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/main/docs/RTX3080-WORKSTATION-REHEARSAL.md)

## CV summary

Software delivery and digital growth professional with eight-plus years across delivery, real estate marketing, SEO, and GEO, and a master’s in software engineering. At Zenith Group, I build Arabic–English assistants using Azure OpenAI and Azure AI Search and own their APIs and release pipelines. My portfolio covers evidence-grounded document processing, human approvals, and measured private inference reliability.

Keep the dates for your hands-on GenAI work separate from the eight-plus years of broader experience.

## CV bullets to tailor

- Built an opt-in source-verification step for NAWA quotation drafts. Through the local GPU gateway, NAWA retained all six source-backed fields on each of two synthetic text quotations and withheld unsupported proposals. [NAWA public case study](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio#rtx-3080-evidence-rehearsal)
- Built and rehearsed a private vLLM gateway with bilingual release checks and rollback. On an RTX 3080 workstation, two load profiles completed 80/80 measured requests, and one restart drill restored successful inference 40.949 seconds after the first observed unready checkpoint. [Workstation report](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/c145f1ebe37da2f8f8274fec49ba32453f67fdd0/docs/RTX3080-WORKSTATION-REHEARSAL.md)
- Built NEXUS approvals tied to the exact request and destination. The workflow records uncertain external outcomes for reconciliation before another attempt. The merged local-pilot integration passed ten GitHub CI checks. [NEXUS case study](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/case-study/NEXUS_AI_CONTROL_CASE_STUDY.md) · [Integration evidence](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/111)
- Built readiness checks in the Zenith Enterprise AI Workspace that separate healthy services, authentication requirements, blocked redirects, and invalid health responses. The controlled development verification recorded 14 passing integration tests. [Zenith case study](https://github.com/shah-hussain-bangash/enterprise-ai-production-systems/blob/main/docs/case-study/ZENITH_ENTERPRISE_AI_WORKSPACE_CASE_STUDY.md)

## Document AI interview walkthrough

For a banking document workflow, lead with [NAWA's frozen quotation evaluation](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/quotation-quality-milestone.md). Exact fields rose from 31 to 48 on that synthetic set, with zero incorrect emissions and 18 abstentions in the candidate. A separate synthetic Arabic tax set still missed all 12 expected rates. Show how the reviewer checks the pinned original page and enters the missing value. Then explain how you would carry the same review pattern into a LangGraph workflow for a cheque amount mismatch. The reviewer study was rehearsed with scripted tasks and awaits independent participants.

## Two-minute demo

Use the [redesigned GPU Operations branch](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/tree/feature/operations-ui-evidence) with its README's CPU demo start command. In a Codespace, use the private forwarded port. Open `/portfolio/` and `/ops/operations/#workstation-evidence` in separate tabs, and sign in with the provided demo credentials.

| Time | Show | Say |
| --- | --- | --- |
| 0:00–0:20 | GPU Evidence | “I built this platform to make private model releases measurable. This archive comes from an RTX 3080 workstation run.” |
| 0:20–0:45 | Load profiles and recovery | “Both profiles completed all requests. At two clients in flight, throughput rose from 10.12 to 11.73 requests per second and p95 first text rose from 77 to 154 milliseconds. One serving restart recovered in 40.949 seconds with zero gateway-unavailable polls.” |
| 0:45–1:10 | Fresh quality challenge and NAWA | “The fresh document test returned 13 of 18 exact matches. One citation pointed to a real source label that omitted the requested fact. I added a field-to-evidence check in NAWA so the model can select only evidence that belongs to that field.” |
| 1:10–1:45 | Guided release rehearsal and audit trail | “These CPU fixtures reproduce a rejected Arabic regression, a valid promotion, and rollback to stable. The audit history preserves the order and outcome.” |
| 1:45–2:00 | Production readiness | “My next acceptance evidence would be a controlled staging release, independently verified bilingual quality, and a measured reviewer pilot.” |

Start the rehearsal early enough to allow its run to finish before the audit segment. If the live environment is unavailable, use the [workstation report](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/c145f1ebe37da2f8f8274fec49ba32453f67fdd0/docs/RTX3080-WORKSTATION-REHEARSAL.md) and the [current portal screenshots](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/tree/feature/operations-ui-evidence#readme).

## Three interview stories

| Story | Decision and trade-off | Measured result and boundary |
| --- | --- | --- |
| **A source label did not support the answer** | A model cited a label that omitted the requested fact. I made the NAWA parser own the value and checked that the model’s selected evidence ID belonged to the same field. The conservative rule can pass valid work to a reviewer. | The fresh GPU challenge scored 13/18. In a separate NAWA rehearsal, both synthetic text quotations retained their six source-backed fields. [GPU challenge](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/c145f1ebe37da2f8f8274fec49ba32453f67fdd0/docs/RTX3080-WORKSTATION-REHEARSAL.md) · [NAWA rehearsal](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio#rtx-3080-evidence-rehearsal) |
| **A restart needed evidence** | I kept the gateway in the request path during a serving restart and required a successful post-outage inference. The metric includes polling and operator restart time, so it measures the actual rehearsal experience. | 40.949 seconds from observed outage to successful inference. Zero gateway-unavailable polls in one workstation drill. [GPU recovery evidence](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/c145f1ebe37da2f8f8274fec49ba32453f67fdd0/docs/RTX3080-WORKSTATION-REHEARSAL.md) |
| **An internal workspace needed trustworthy readiness** | At Zenith, I gave independent services clear readiness outcomes and kept sign-in at the owning application boundary. I chose a bounded server-side check so operators can distinguish an access problem from an invalid response. | Four response classes were exercised and 14 integration tests passed. Workplace adoption, triage time savings, and cost remain pending. [Delivery evidence](ENTERPRISE_AI_DELIVERY_EVIDENCE.md) |

For a Senior AI Engineer interview, lead with the citation failure and the release gate. For an AI Solutions Architect interview, add the approval boundary, recovery objectives, and the cost comparison you would require before selecting a hosting model.
