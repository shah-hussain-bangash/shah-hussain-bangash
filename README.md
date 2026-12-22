# Shah Hussain Bangash

**Senior AI Engineer · Enterprise GenAI & Governed Agents**

[AI Engineering Portfolio](https://huggingface.co/spaces/shahhussain5592/AI-Engineering-Portfolio) · [Portfolio Video](https://youtu.be/larVeHcsgnU) · [LinkedIn](https://www.linkedin.com/in/shah-hussain-bangash-8b3b87141/)

Dubai, UAE · Master’s in Software Engineering · 8+ years across software delivery and digital growth, including real estate marketing, SEO and GEO.

At Zenith Group, I build Arabic–English AI assistants with Azure OpenAI and Azure AI Search and own their APIs and release pipelines.

In NAWA’s synthetic quotation benchmark, 63 of 72 prefill suggestions were source-backed.

[CV](docs/SENIOR_AI_ENGINEER_CV.md) · [Role fit and evidence gaps](docs/ROLE_TARGETING_PACK.md) · [Interview walkthroughs](docs/FLAGSHIP_INTERVIEW_WALKTHROUGHS.md)

## Featured AI case studies

| Project | What I built |
| --- | --- |
| [NAWA Document Intelligence](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio) | Arabic–English quotation extraction and comparison with source evidence and independent human review. A 10-file synthetic holdout improved from 33 to 43 exact matches out of 54 field slots. [Evaluation](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/bilingual-quotation-evaluation.md). |
| [NEXUS AI Control](https://github.com/shah-hussain-bangash/nexus-ai-control) | Governed agent execution with request-bound approvals and reconciliation after uncertain outcomes. Before dispatch, the worker blocks queued work if the tool contract changes or the independent reviewer loses required access. [Tool contract](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/DISPATCH_TOOL_CONTRACT.md) · [Reviewer access](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/DISPATCH_REVIEWER_ACCESS.md) · [Focused Windows and Linux CI](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/50063176238). |
| [Private GPU Inference & Reliability Platform](https://github.com/shah-hussain-bangash/private-gpu-inference-platform) | Private model serving with bilingual release gates, rollback and incident diagnostics. On an RTX 3080, both load profiles completed 80/80 requests combined and inference recovered in 40.949 s after an observed outage. [Workstation evidence](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/c145f1ebe37da2f8f8274fec49ba32453f67fdd0/docs/RTX3080-WORKSTATION-REHEARSAL.md). |
| [FinAgent Enterprise](https://github.com/shah-hussain-bangash/finagent-enterprise) | I built a synthetic AML investigation workflow that ties independent reviewer decisions to report versions and evidence snapshots. All five GitHub Actions jobs passed on the tested revision. [Walkthrough at `6c0bb87`](https://github.com/shah-hussain-bangash/finagent-enterprise/blob/6c0bb8714e8f4abe991712692b01cffbd32bb73f/docs/workspace-demo-walkthrough.md) · [CI results](https://github.com/shah-hussain-bangash/finagent-enterprise/actions/runs/44917079385) |

[Dubai AI interview kit](docs/DUBAI_AI_INTERVIEW_KIT.md) · Two-minute demo, CV bullets, and three measured engineering stories.

For a quick technical review, start with the [NAWA walkthrough](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio#see-the-workflow) and [bilingual evaluation](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/bilingual-quotation-evaluation.md). Then open the [NEXUS dispatch architecture decision](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/ADR-DISPATCH-REVALIDATION.md) and [focused CI](https://github.com/shah-hussain-bangash/nexus-ai-control/actions/runs/50063176238).

## How to review my work

These portfolio evaluations use synthetic data. The RTX 3080 figures come from a local workstation rehearsal.

1. **NAWA (60 seconds).** [Open the demo](https://nawa-document-intelligence-demo.onrender.com/) or [read the evaluation](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/bilingual-quotation-evaluation.md). Normalizing bidirectional formatting marks improved exact matches from 33 to 43 of 54 field slots across ten synthetic files. The candidate left all 11 slots with no source evidence unresolved.
2. **NEXUS (45 seconds).** [Read the recovery drill](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/PROCUREMENT_RECOVERY_DEMO.md). After a simulated lost response, the connector verified the original receipt and recorded one purchase without replay.
3. **Private GPU (45 seconds).** [Check the release-gate CI](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/actions/runs/47135650754) and [workstation evidence](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/main/docs/RTX3080-WORKSTATION-REHEARSAL.md). CI checks rejected releases and rollback. The separate RTX 3080 rehearsal matched 80 of 80 expected streaming responses.

For banking roles, see [FinAgent’s release evidence](https://github.com/shah-hussain-bangash/finagent-enterprise/blob/main/docs/05-testing-evidence/13-CURRENT-STATUS-AND-RELEASE-EVIDENCE.md): 724 integration tests passed and 11 were deselected in the documented run.

## Portfolio Video

[![Watch Shah Hussain Bangash’s portfolio walkthrough on YouTube](https://img.youtube.com/vi/larVeHcsgnU/hqdefault.jpg)](https://youtu.be/larVeHcsgnU)

▶ [Watch my portfolio walkthrough on YouTube](https://youtu.be/larVeHcsgnU)

## Architecture & Engineering Case Studies

| Case study area | Evidence and scope |
| --- | --- |
| **AI Solutions Architecture Case Studies** | [NAWA architecture and design decisions](https://github.com/shah-hussain-bangash/ai-system-design/blob/main/projects/nawa-document-intelligence/README.md) — service boundaries, source versioning, human review, storage choices and failure handling. |
| **Enterprise Architecture Case Studies** | [Zenith Enterprise AI Workspace](https://github.com/shah-hussain-bangash/enterprise-ai-production-systems/blob/main/docs/case-study/ZENITH_ENTERPRISE_AI_WORKSPACE_CASE_STUDY.md) — independent application access boundaries and controlled connection verification. |
| **Real-World AI Pilot Results** | [Pilot measurement protocol and reporting](docs/ZENITH_PILOT_MEASUREMENT.md) — real workplace results are **pending**; the current calculator was checked with synthetic inputs. |
| **Bilingual AI Evaluation Benchmarks** | [NAWA quotation quality and error analysis](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/quotation-quality-milestone.md) · [Private-model bilingual evaluation](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/main/docs/RTX3080-WORKSTATION-REHEARSAL.md#procurement-prompt-experiments) — language-specific accuracy, abstentions, regressions and documented limitations. |
| **AI Incident Recovery and Rollback Case Study** | [Private inference recovery and release decisions](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/main/docs/CASE-STUDY.md) — controlled outage recovery, bilingual quality gates and Kubernetes rollback rehearsals; fixture and real-model evidence have separate scopes. |
| **Governed CRM Integration Case Study** | [CRM reconciliation and contact-permission controls](https://github.com/shah-hussain-bangash/dubai-property-developers/blob/main/docs/saas-pilot/CRM-RECONCILIATION.md) — organization-scoped sync, minimal contact data, stable references and uncertain-outcome reconciliation. Local synthetic rehearsals are recorded; live sandbox acceptance remains pending. |

[Flagship verification index](docs/FLAGSHIP_ENGINEERING_EVIDENCE.md) · Tests, CI, local packaging, security, and architecture trade-offs for NAWA, NEXUS, and Private GPU.

- [Enterprise AI delivery evidence](docs/ENTERPRISE_AI_DELIVERY_EVIDENCE.md) covers my Zenith integration decisions, NAWA evaluation and NEXUS governance tests.
- [NAWA walkthrough and validation evidence](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio#project-evidence) cover document intake, comparison and reviewer workflows. The public preview uses synthetic data and temporary storage.
- [NAWA mixed-script OCR regression](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/main/evidence/mixed-script-ocr-2026-12-04.json) records 12/12 exact fields across two synthetic mixed-language scans after the fix. Arabic-only scans still required review.
- [NEXUS browser release check](https://github.com/shah-hussain-bangash/nexus-ai-control/blob/main/docs/FLAGSHIP_DEMO_GUIDE.md#automated-browser-release-check) and [pilot integration CI](https://github.com/shah-hussain-bangash/nexus-ai-control/pull/111) cover the reproducible governance workflows.
- [Private inference architecture case study](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/main/docs/CASE-STUDY.md) covers release decisions and Kubernetes recovery rehearsals. The [RTX 3080 workstation report](https://github.com/shah-hussain-bangash/private-gpu-inference-platform/blob/c145f1ebe37da2f8f8274fec49ba32453f67fdd0/docs/RTX3080-WORKSTATION-REHEARSAL.md) records real GPU serving and recovery. A fresh procurement challenge scored 13/18 exact matches, and enterprise acceptance remains open.
- [Zenith Enterprise AI Workspace case study](https://github.com/shah-hussain-bangash/enterprise-ai-production-systems/blob/main/docs/case-study/ZENITH_ENTERPRISE_AI_WORKSPACE_CASE_STUDY.md) records 14 passing integration tests on controlled fixtures. Live adoption and time savings are still to be measured.

## AI automation

[Watch the two-minute n8n CRM walkthrough](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/main/docs/case-study-assets/n8n_CRM_Evidence_Walkthrough.mp4) · Recorded synthetic execution evidence

[n8n AI Automation Portfolio](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio) — 24 importable workflow exports covering AI-assisted CRM, approval-based communications, content publishing and website intelligence. The December 15 verification report records structural validation for all 24 exports and 23 repeatable fixture cases across six workflows. GitHub Actions run #27 repeated the isolated checks and retained the execution outputs.

[![n8n portfolio verification — recorded isolated execution evidence](https://raw.githubusercontent.com/shah-hussain-bangash/n8n-ai-automation-portfolio/main/docs/images/execution-evidence/portfolio-verification.png)](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/main/docs/evidence/README.md)

[Project showcase](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio#engineering-showcase) · [Evidence index](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/main/docs/evidence/README.md) · [17 December verification · 48 tests and two passing CI runs](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/main/docs/evidence/README.md#17-december-review-verification) · [Visual gallery](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/main/docs/GALLERY.md)

The [two-minute real estate lead case study](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/main/docs/REAL_ESTATE_LEAD_CASE_STUDY.md) traces a synthetic enquiry through Odoo lookup, AI drafting and Slack approval. In the recorded rehearsal, the approved enquiry reached both delivery endpoints and two denied replays updated the same lead without sending. The [EspoCRM regression report](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/main/docs/evidence/2026-12-14/espocrm-export-regression.json) records five passing cases, including a lead message with quotation marks. Both rehearsals used simulated integrations.

The [n8n Cloud intake test](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/main/docs/evidence/2026-12-16/n8n-cloud-intake-dry-run.md) shows one accepted synthetic enquiry and two rejected inputs, with execution screenshots and an importable test workflow. The Cloud draft tested intake validation with the CRM disconnected.

The [merged website-to-CRM integration](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/e0164d183ae127d1b2f75913e974ece34a2a5e40/docs/REAL_ESTATE_LEAD_CASE_STUDY.md#verified-website-to-crm-and-email-rehearsal) adds actual disposable n8n/Odoo persistence, exact-draft approval checks and one approved synthetic email captured in Mailpit. Verification includes 27 local enquiry tests and a controlled lost-acknowledgement test that blocks replay after SMTP acceptance. [Post-merge CI passed](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/actions/runs/49982641131). The reviewer was simulated; live deployment, authenticated human review and external-recipient delivery remain pending.

The [merged offline ledger backup and quarantined restore](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/0eb84c99b19f2c2f2d79a05acc0da7cd83496b4f/docs/LEDGER-BACKUP-RESTORE.md) adds consistent SQLite snapshots, checksum validation and a restore that cannot resume delivery automatically. The [reviewed candidate’s hosted check](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/actions/runs/49995166916) passed all **34 tests**, including seven recovery tests, plus the disposable CRM/SMTP rehearsal. Stale snapshots remain quarantined until external reconciliation; Odoo recovery, encrypted scheduled backups and measured production recovery times remain pending.

[AI Chatbot Development for Real Estate](https://github.com/shah-hussain-bangash/AI-Chatbot-Development-for-Real-Estate) documents a published Landbot demo, three case studies with synthetic QA screenshots, and importable n8n workflows for EspoCRM and Odoo. The QA runs verified routing and spreadsheet receipts. A [Landbot QA form test](https://github.com/shah-hussain-bangash/AI-Chatbot-Development-for-Real-Estate#full-contact-payload-and-replay) verified all four mapped fields in n8n Cloud, including the international phone prefix. Missing email stopped before the webhook. The Odoo write and duplicate check remain pending.

## Additional Projects

| Project | What it demonstrates |
| --- | --- |
| [Adaptive SQL Tutor](https://github.com/shah-hussain-bangash/adaptive-sql-tutor) | I built a FastAPI tutor that changes its hints based on SQL mistakes and repeated attempts. Implemented unaided assessments and aggregate reporting for an adaptive-versus-fixed-hints pilot. [11 passing tests on Python 3.11 and 3.12](https://github.com/shah-hussain-bangash/adaptive-sql-tutor/actions/runs/46840545678) · [Educator review and pilot plan](https://github.com/shah-hussain-bangash/adaptive-sql-tutor/blob/main/docs/SQL-Tutor-Educator-Review-and-Pilot.md). Educator review and learner results are pending. |
| [Aviation Intelligence Nexus](https://github.com/shah-hussain-bangash/aviation-intelligence-nexus) | I redesigned the flight-data audit to run month by month and reconciled **2.84 million historical US domestic flight records**. [75-second walkthrough](https://github.com/shah-hussain-bangash/aviation-intelligence-nexus/blob/main/docs/case-study/assets/aviation-intelligence-nexus-walkthrough.mp4) · [Tableau workbook](https://github.com/shah-hussain-bangash/aviation-intelligence-nexus/blob/main/docs/tableau/README.md) · [Analysis report](https://github.com/shah-hussain-bangash/aviation-intelligence-nexus/blob/main/docs/tableau/ANALYSIS_REPORT.md) |
| [DataNexus AI Enterprise](https://github.com/shah-hussain-bangash/datanexus-ai-enterprise) | I built a local data pipeline and six-page Power BI report with validated NYC taxi data and stored MTA transit observations from bounded collection runs. The January 2024 report covers **2.93 million accepted trips with January pickup dates**. [Power BI project](https://github.com/shah-hussain-bangash/datanexus-ai-enterprise/tree/main/dashboards/powerbi) |
| [IndustrialAI Sentinel](https://github.com/shah-hussain-bangash/industrialai-sentinel) | Runnable local demo for equipment condition monitoring, maintenance review, and work-order tracking. |
| [SupplyPilot AI](https://github.com/shah-hussain-bangash/supplypilot-ai) | Procurement prototype covering supplier quotations, approval, simulated purchasing, and invoice reconciliation. |

### Edge AI and semiconductor engineering

[EDGEOPS](https://github.com/shah-hussain-bangash/ai-edge-semiconductor-career-projects) — I built a local industrial-operations prototype with authenticated APIs, synthetic observation evidence, incidents and maintenance drafts. Verified evidence covers installation, recovery, retained source snapshots, offline capture summaries and delivery integrity checks; four CI workflow families passed at reviewed commit `63411f9`. Hardware connection and physical validation are pending. [Project evidence](docs/edgeops/EVIDENCE.md) · [Visual walkthrough](docs/edgeops/VISUAL-WALKTHROUGH.md) · [PDF brief](docs/edgeops/EDGEOPS-Software-Evidence-Brief.pdf) · [Hardware preparation pack](docs/edgeops/HARDWARE-ARRIVAL-PACK.md) · [Draft implementation](https://github.com/shah-hussain-bangash/ai-edge-semiconductor-career-projects/pull/2)

## Selected Research & Publications

I’ve co-authored research on applied machine learning, IoT security, and intelligent transport. The related projects show how I apply model evaluation, governance, and system design in my engineering work.

| Selected publication | Related engineering work |
| --- | --- |
| [A Comparative Analysis of Intrusion Detection in IoT Network Using Machine Learning](https://doi.org/10.1007/978-3-031-05752-6_10) (2022) | [NEXUS AI Control](https://github.com/shah-hussain-bangash/nexus-ai-control) |
| [Integrating Machine Learning and Deep Learning Approaches for Efficient Malware Detection in IoT-Based Smart Cities](https://jcbi.org/index.php/Main/article/view/246) (2023) | [EDGEOPS](https://github.com/shah-hussain-bangash/ai-edge-semiconductor-career-projects) |
| [Cruising into the Future: Navigating the Challenges and Advancements in Autonomous Vehicle Technology](https://jcbi.org/index.php/Main/article/view/245) (2023) | [Aviation Intelligence Nexus](https://github.com/shah-hussain-bangash/aviation-intelligence-nexus) |

[Selected publications by topic](research/PUBLICATIONS.md) · [Google Scholar](https://scholar.google.com/citations?user=GAg6zsMAAAAJ&hl=en)

## Selected Web Delivery

I contributed to website development, deployment, and business integrations for Zenith Group’s real estate websites. [Zenith Group web delivery case studies](https://github.com/shah-hussain-bangash/zenith-group-web-development-portfolio#featured-case-studies)

My [AI-assisted website portfolio](https://github.com/shah-hussain-bangash/AI-Assisted-Web-Development-Portfolio) includes a 145-entry public catalog, six documented website case studies and 13 genuine desktop/mobile/Arabic-state captures. The dated review records navigation and sampled interface behaviour; message delivery and business outcomes remain unverified.

## SEO Engineering & Digital Growth

[END-TO-END SEO — ZENITH GROUP](https://github.com/shah-hussain-bangash/END-TO-END-SEO-ZENITH-GROUP) — evidence-led technical SEO, Google Search Console, performance, AEO and GEO. The reported program scope is 320 websites; the public registry contains one verified implementation case study and one active implementation project.

[SEO-001 — Zenith Developer](https://github.com/shah-hussain-bangash/zenithdeveloper.com) — flagship WordPress/Elementor SEO implementation in progress; documented Search Console baseline and first verified legacy 410 → 301 redirect. [Actual remediation evidence](https://github.com/shah-hussain-bangash/zenithdeveloper.com/blob/main/docs/implementation-log.md). No ranking improvement claimed.

[SEO-002 — Average Rental Yield Dubai](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com) — V9–V13 implementation history, six verified permanent redirects, mobile Lighthouse performance improved from 89 to 99, and mobile hero payload reduced from 283 KB to 58 KB. The area guide achieved 100/100 mobile and desktop Lighthouse performance. [Actual screenshots and metrics](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/tree/main/evidence) · [Reproducible audit script](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/blob/main/tools/audit_site.py). Ranking uplift and acquired backlinks remain unverified.

**Selected SEO proof images — Average Rental Yield Dubai (16 December 2026)**

| Lighthouse mobile 100/100 (area guide) | Live SEO automation (passed) |
|---|---|
| [![Actual Google PageSpeed report](https://raw.githubusercontent.com/shah-hussain-bangash/averagerentalyielddubai.com/main/evidence/screenshots/area-guide-pagespeed-mobile.png)](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/blob/main/evidence/screenshots/area-guide-pagespeed-mobile.png) | [![Actual successful GitHub Actions public SEO smoke test](https://raw.githubusercontent.com/shah-hussain-bangash/averagerentalyielddubai.com/main/evidence/screenshots/github-actions-seo-audit-run-1.jpg)](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/actions/runs/49772745013) |

[Search Console screenshot evidence](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/blob/main/evidence/gsc-baseline-2026-12-16.md) · [Structured data proof](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/actions/runs/49773302030) · [Executive PDF](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/blob/main/docs/SEO-001-Executive-Case-Study.pdf) · [Full evidence gallery](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/blob/main/evidence/README.md). Lighthouse scores are lab evidence, not proof of improved search rankings.

## Technical writing and interview demos

- [When should a document AI assistant prefill a field?](docs/TECHNICAL_NOTE_DOCUMENT_EVIDENCE.md)
- [An agent timed out after calling a tool. Should it retry?](docs/TECHNICAL_NOTE_GOVERNED_RETRIES.md)
- [Testing n8n workflow behavior with isolated fixtures](docs/TECHNICAL_NOTE_N8N_FIXTURE_TESTS.md)
- [Five-minute walkthroughs for NAWA, NEXUS and Private GPU](docs/FLAGSHIP_INTERVIEW_WALKTHROUGHS.md)
- [AI architecture interview guide](docs/AI_ARCHITECTURE_INTERVIEW_GUIDE.md)
- [Dubai AI job search plan and historical shortlist](docs/DUBAI_AI_JOB_SEARCH.md)
- [Role-targeting pack](docs/ROLE_TARGETING_PACK.md)
- [Application evidence tracker template](docs/APPLICATION_EVIDENCE_TRACKER.md)
- [Portfolio validation status](docs/PORTFOLIO_VALIDATION_STATUS.md)

## Contact

For Senior AI Engineer opportunities in Dubai, reach me on [LinkedIn](https://www.linkedin.com/in/shah-hussain-bangash-8b3b87141/). [One-page CV draft](docs/SENIOR_AI_ENGINEER_CV.md).
