# Testing n8n workflow behavior with isolated fixtures

An exported n8n workflow can be structurally valid and still report the wrong result. In the analytics suite, PageSpeed could continue when the response did not contain a valid score. The ranking collector searched the entire URL string, so a result mentioning the target domain in its path could be counted as a match.

I tested the actual workflow guards, transformation nodes, and status paths in **n8n 2.50.6**. The test variants inject known provider replies and substitute a test receiver or no-op writer for the external service. The input, transformations, routing, and assertions are versioned so someone else can reproduce the result.

| Case | Expected behavior | Observed after the fix |
| --- | --- | --- |
| PageSpeed performance score is valid | Record the score | The fixture response was mapped to 82 and reached the writer |
| PageSpeed response carries an upstream error | Skip the write and return an error status | No row reached the writer and the collector returned an error |
| A different host mentions the target domain in its path | Continue to the matching hostname | The collector ignored the unrelated URL and returned position 3 |
| No organic result matches | Retain the observation that the keyword was absent | The workflow returned a null rank and `Found: false` |

The analytics run covers ten cases, including valid and missing-input paths for GA4 and Search Console. The same repository records separate uptime and lead-intake rehearsals. These tests establish the behavior of the workflow logic inside n8n. A connected test would still need to prove provider authentication, rate limits and destination writes.

[Execution evidence](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/main/docs/collector-execution-2026-12-04.json) · [Reproduction script](https://github.com/shah-hussain-bangash/n8n-ai-automation-portfolio/blob/main/scripts/rehearse_collectors.py)
