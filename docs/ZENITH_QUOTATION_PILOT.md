# Zenith quotation-review pilot

**Status:** Ready for an internal rehearsal. No workplace results have been recorded.

Measure two things separately: how accurately NAWA prefills quote fields before a reviewer edits them, and how review time and final correctness compare with the existing manual process.

## Run the pilot

1. **Agree the scope.** Ask the Zenith workflow owner to approve offline use of historical supplier quotations and name a facilitator, at least two reviewers and an independent scorer. Start with 12 de-identified quotations, six Arabic-only and six mixed-script, if available. Include clear scans, challenging scans and conflicting values. Record the tested NAWA revision and the mix actually available.
2. **Prepare the answer key.** Before running NAWA, independently label supplier, currency, subtotal, VAT rate, VAT amount and total where supported by the document. Resolve disagreements from the source pages. Keep the answer key, source pages and participant assignments inside Zenith.
3. **Balance the review order.** Each document gets a manual review and an AI-assisted review by different people. Swap the assignments halfway so both people work in both modes. Keep the two reviews independent. Assign which mode starts first before each pair and record that assignment and the active time from opening the task to submitting the decision. Preserve an incomplete attempt if a reviewer cannot finish. Freeze these rules before seeing results.
4. **Score both outputs.** Score the original NAWA draft before any manual corrections. For answer-key fields, record exact, incorrect or abstained. A failed extraction counts as abstained where no values were emitted. Capture upload-to-draft or upload-to-failure time. Have the scorer check the final manual and assisted decisions against the same answer key and the required review status. Score outcomes without exposing which workflow produced them where practical.
5. **Compute and verify.** Copy the [blank export template](zenith/quotation-pilot-export-template.json) into the approved workspace. Add one `paired_tasks` row and one `quotation_drafts` row per document. Follow the [measurement guide](ZENITH_PILOT_MEASUREMENT.md) for field definitions and summarization. Compare final correctness for all started reviews alongside the time difference for completed, correct pairs. Ask the workflow owner to verify the exact aggregates cleared for public disclosure.

The sample size is a starting point for workflow feedback. For estimates of live adoption or cost, collect the operational evidence separately. Report every language cohort tested and any incomplete or failed tasks. Publish only approved aggregate results.
