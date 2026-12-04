# When should a document AI assistant prefill a field?

In procurement, an extracted amount can influence a purchase decision. NAWA associates suggestions with source evidence, keeps the source version attached to the draft, and routes uncertain results to an independent reviewer. That lets the reviewer inspect where the value came from and decide whether it belongs in the comparison.

A permissive extractor can prefill more fields. It can also leave the reviewer checking plausible suggestions that cite the wrong text. Requiring matching source evidence reduces how often the assistant can prefill a field. Missing-value behavior also becomes testable: the assistant should leave the field unresolved when the evidence is absent.

In one **18-document synthetic model replay**, the evidence gate retained **26 of 63 exact candidate citations** and improved the handling of missing fields from **0 of 9 to 9 of 9**. A separate deterministic portal benchmark offered **63 of 72 source-backed suggestions** across twelve synthetic text quotations. These are two different tests. Neither measures field accuracy or time saved on operational documents.

For a real pilot, compare matched manual and assisted reviews. Record active review time, the fields corrected by the reviewer, and final field accuracy. Report exact values and citation quality separately for English and Arabic so a strong result in one language does not hide a weak result in the other.

[Public NAWA walkthrough](https://github.com/shah-hussain-bangash/nawa-document-intelligence-portfolio) · [Recorded evidence and pilot protocol](ENTERPRISE_AI_DELIVERY_EVIDENCE.md#nawa-keep-extracted-values-traceable)
