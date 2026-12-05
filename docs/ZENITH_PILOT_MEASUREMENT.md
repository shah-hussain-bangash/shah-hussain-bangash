# Zenith pilot measurement and reporting

Use this companion to the [delivery case study](ENTERPRISE_AI_DELIVERY_EVIDENCE.md#zenith-enterprise-ai-workspace). The calculator was checked with synthetic inputs. Real pilot results have not been recorded. Start with the [quotation-review pilot runbook](ZENITH_QUOTATION_PILOT.md) and the [blank export template](zenith/quotation-pilot-export-template.json).

## Export from approved sources

Keep source logs, prompts, documents, and operator identifiers in the approved workspace. Assemble one local JSON file from approved aggregates and timed observations. Do not commit the input file.

| JSON key | Required fields |
| --- | --- |
| `baseline`, `pilot` | Leave both null for a controlled review pilot with no operational windows. Otherwise each object has ISO dates `start` and `end`; integer counts `active_operators`, `completed_queries`, and `failed_queries`; duration arrays `successful_gateway_latency_ms` and `connection_triage_seconds`; and `cost`. |
| `cost` within each window | Use null if unavailable. Otherwise record the measured `amount` as a decimal string, `currency` as AED or USD, and `basis` as model, platform, or model_and_platform. |
| `paired_tasks` | Each object has the assigned start `order` of manual_first or assisted_first, durations `manual_seconds` and `assisted_seconds` (null if incomplete), and independently assessed Boolean `manual_correct` and `assisted_correct` fields. Set correctness to false for incomplete attempts, which the report counts separately. |
| `quotation_drafts` (optional) | One row per unique evaluated quotation. Use `language` (ar, mixed, or en), the integer counts `expected_fields`, `exact_fields`, `incorrect_fields`, `abstained_fields`, and numeric `elapsed_ms`. The three outcome counts must sum to the expected fields. Keep the case-level worksheet private. |
| `quotation_run_cost` (optional) | Leave null if unmeasured. If measured, provide the `amount`, `currency` and `basis` for the same attempts in `quotation_drafts`. The calculator divides by all attempted documents, including failures. |

Example paired row: `{"order":"manual_first","manual_seconds":120,"assisted_seconds":95,"manual_correct":true,"assisted_correct":true}`. Example draft row: `{"language":"ar","expected_fields":6,"exact_fields":4,"incorrect_fields":1,"abstained_fields":1,"elapsed_ms":900}`. The values illustrate the format.

When reporting operational windows, use comparable date ranges, operator definitions, and task categories. Document the deployed revision, source systems, comparison method, and ownership separately. Count distinct operators in the approved source. Keep gateway latency samples to successful requests within each window.

## Calculate and review

```bash
python3 scripts/summarize_zenith_pilot.py /approved/pilot-export.json > /approved/pilot-aggregate.json
```

The report gives volume, p95 and median latency or triage time, and measured cost per completed query when supplied. Negative time differences are included. The paired timing result includes only complete, independently correct pairs and reports how many were excluded. The report separately counts correct, incorrect and incomplete reviews in both modes across all started pairs. Draft accuracy and latency are grouped by language. It reports the observed time saved in the sample without projecting a monthly total.

Have the workplace owner verify the figures and approve any external disclosure before adding results to the public case study.
