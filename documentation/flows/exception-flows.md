# Exception Flows and Edge Cases

## Email/Gmail Exceptions

### EF-1 Gmail API unavailable

1. Retry with exponential backoff and jitter.
2. If retry budget exhausted, place message reference in retry queue.
3. Trigger alert if outage threshold exceeded.

### EF-2 OAuth token expired/revoked

1. Attempt token refresh.
2. On refresh failure, mark integration degraded and alert.
3. Pause ingestion safely to avoid repeated auth failures.

### EF-3 Malformed MIME / unreadable body

1. Attempt alternate MIME parts.
2. If all fail, store raw payload pointer and mark `needs_review`.

## Extraction Exceptions

### EF-4 Subject contains no obvious product clues

1. Run full-body extraction as fallback.
2. If still uncertain, classify as `unstructured_inquiry` and route to review.

### EF-5 Multiple conflicting quantities/prices

1. Prefer values nearest product token group.
2. If conflict persists, keep top candidate + conflict notes and route to review.

### EF-6 Customer sends free-form narrative paragraph

1. Use LLM with few-shot prompt for row segmentation.
2. Enforce schema parser and reject hallucinated fields.

### EF-7 Mixed languages / locale number formats

1. Detect locale.
2. Parse number/currency with locale-aware strategy.
3. If ambiguous decimal/thousand separator remains, require review.

### EF-8 Very large email body or attachment text

1. Chunk text safely.
2. Extract per chunk.
3. Merge and deduplicate rows across chunks.

### EF-9 Prompt/model failure or timeout

1. Retry with same model once.
2. Fallback to backup model.
3. If both fail, persist partial rule-based output and mark `needs_review`.

## Persistence and Export Exceptions

### EF-10 Postgres transient failure

1. Retry transaction.
2. If persistent failure, write to durable staging and retry asynchronously.

### EF-11 CSV write failure (filesystem/storage)

1. Keep DB transaction committed.
2. Queue export retry job.
3. Emit alert after threshold.

### EF-12 Partial success (DB success, CSV failed)

1. Final status = `persisted_pending_export`.
2. Reconciler job retries CSV generation until success or manual intervention.

## Data Quality Exceptions

### EF-13 Missing mandatory fields

1. Attempt inferencing from context.
2. If still missing, route to review with highlighted missing fields.

### EF-14 Suspected duplicate rows

1. Mark duplicates with reason and confidence.
2. Auto-merge only when duplicate confidence exceeds threshold.

### EF-15 Hallucinated values from model

1. Reject values unsupported by source text spans.
2. Require evidence mapping (character offsets or snippet references) for accepted rows.
