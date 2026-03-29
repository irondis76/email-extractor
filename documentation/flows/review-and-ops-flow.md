# Manual Review and Operations Flow

## Review Queue Flow

1. Rows marked `needs_review` are inserted into review queue.
2. Reviewer sees original subject/body snippets and extracted fields with confidence.
3. Reviewer edits fields, selects reason codes, and submits.
4. Corrected rows are persisted with full audit trail.
5. Learning signals are stored for rule/prompt improvement.

## Operations Runbook Flow

1. Monitor dashboard for ingestion lag, failure counts, and model latency.
2. If failures spike:
   - Check Gmail quota/auth health.
   - Check OpenAI latency/error rates.
   - Check Postgres availability and lock contention.
3. Execute replay for failed messages after issue resolution.
4. Produce daily reconciliation report:
   - Emails ingested
   - Rows extracted
   - Rows reviewed
   - CSV files generated
   - Failed/retired items

## SLA Escalation

1. P1: ingestion stopped or DB unavailable.
2. P2: extraction accuracy degradation beyond threshold.
3. P3: delayed CSV export while ingestion/persistence remain healthy.
