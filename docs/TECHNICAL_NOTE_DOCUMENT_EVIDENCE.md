# When should a document AI assistant prefill a field?

In procurement, an extracted tax rate can change a supplier comparison. I built NAWA to attach suggestions to the original page and source version so an independent reviewer can check the value before approving it. Bilingual scans exposed a harder problem. OCR can make a plausible value easy to find while dropping the line that contradicts it.

## Measure recognition, extraction and evidence separately

| Evaluation | What I measured | Result |
| --- | --- | --- |
| [Arabic retail receipt OCR](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/ab8555489a46c23cb762992a2062c4b283df764c/evidence/arareceipt-region-benchmark.md) | Numeric recognition inside annotated amount regions from 16 public receipt images | On regions from the Arabic-only receipt cohort, exact matches went from 20/23 with English OCR to 21/23 using English and Arabic. On regions from mixed-script receipts, they went from 12/20 to 13/20. |
| [NAWA supplier quotation benchmark](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/ab8555489a46c23cb762992a2062c4b283df764c/evidence/quotation-quality-milestone.md#evaluation) | End-to-end extraction on synthetic quotations. The frozen set contained nine fresh fixtures and three previously seen scan controls. Eleven of the twelve documents were parseable. | The candidate matched 48/49 supported values. Six of eleven parseable documents were complete, and all 48 emitted citations verified against the original pages and document hashes. |
| [Arabic quotation tax evaluation](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/ab8555489a46c23cb762992a2062c4b283df764c/evidence/quotation-quality-milestone.md#follow-up-verification--4-december-2026) | Tax extraction on six new synthetic Arabic quotations, each rendered at three scan settings | The candidate missed all 12 expected tax rates across the 18 renditions. In the six remaining renditions where the source did not support a rate, it left the field blank. |

The receipt experiment starts with the region already identified. A quotation system must locate the field, read the relevant text and determine whether it supports the proposed value. The document-level completeness figure shows how many drafts had every expected field. Human review still applies to each draft. The Arabic tax counts describe renditions of six documents, with repeated layouts across scan settings.

## The design decision

On one synthetic quotation with conflicting tax rates, the OCR output preserved a readable 4% and dropped the competing Arabic tax line. A guard that checks only the extracted text can miss that conflict. In the candidate portal, tax therefore starts blank on OCR-backed drafts. The human reviewer enters the rate from the pinned original, and the earlier OCR suggestion stays in the evidence history. Browser rehearsals verified that the reviewer could cancel the conflicting example and enter a valid rate using English or Arabic numerals. [Manual tax review evidence](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio/blob/ab8555489a46c23cb762992a2062c4b283df764c/evidence/quotation-quality-milestone.md#manual-tax-entry-for-scanned-quotations--4-december-2026)

The evidence gate has a separate trade-off. In an 18-document synthetic model replay, it retained 26 of 63 exact candidate citations and improved missing-field handling from 0 of 9 to 9 of 9. A separate deterministic portal benchmark offered 63 of 72 source-backed suggestions across twelve synthetic text quotations. [Evidence-gate results and portal benchmark](ENTERPRISE_AI_DELIVERY_EVIDENCE.md#nawa-keep-extracted-values-traceable)

## What I would measure in a workplace pilot

I would track first-pass exact values, incorrect prefills, abstentions, corrections and active review time. I would report Arabic-only results alongside English and mixed-language results, and break out the scanned documents by layout and legibility. That comparison needs approved, anonymised quotations and checked reference answers. The evaluations above establish behavior on the recorded inputs. Workplace accuracy and review-time savings are still open. [Public NAWA walkthrough](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio)
