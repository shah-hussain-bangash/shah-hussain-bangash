# Zenith pilot measurement and reporting

Use this companion to the [delivery case study](ENTERPRISE_AI_DELIVERY_EVIDENCE.md#zenith-enterprise-ai-workspace). The calculator was checked with synthetic inputs. Real pilot results have not been recorded.

## Export from approved sources

Keep source logs, prompts, documents, and operator identifiers in the approved workspace. Assemble one local JSON file from approved aggregates and timed observations. Do not commit the input file.

| JSON key | Required fields |
| --- | --- |
| `baseline`, `pilot` | Each object has ISO dates `start` and `end`; integer counts `active_operators`, `completed_queries`, and `failed_queries`; duration arrays `successful_gateway_latency_ms` and `connection_triage_seconds`; and `cost`. |
| `cost` within each window | Use null if unavailable. Otherwise record the measured `amount` as a decimal string, `currency` as AED or USD, and `basis` as model, platform, or model_and_platform. |
| `paired_tasks` | Each object has an `order` of manual_first or assisted_first, durations `manual_seconds` and `assisted_seconds` (null if incomplete), and independently assessed Boolean `manual_correct` and `assisted_correct` fields. |

Use comparable date ranges, operator definitions, and task categories. Document the deployed revision, source systems, comparison method, and ownership separately. Count distinct operators in the approved source. Keep gateway latency samples to successful requests within each window.

## Calculate and review

```bash
python3 scripts/summarize_zenith_pilot.py /approved/pilot-export.json > /approved/pilot-aggregate.json
```

The report gives volume, p95 and median latency or triage time, and measured cost per completed query when supplied. Negative time differences are included. The matched-task result includes only complete, independently correct pairs and reports how many were excluded. It reports the observed time saved in the sample without projecting a monthly total.

Have the workplace owner verify the figures and approve any external disclosure before adding results to the public case study.
