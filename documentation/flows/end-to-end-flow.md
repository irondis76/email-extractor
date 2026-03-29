# End-to-End Processing Flow

## Happy Path

1. Ingestion worker reads new Gmail message.
2. Idempotency check confirms message not previously processed.
3. MIME parser extracts normalized subject and body text.
4. Preprocessor removes reply/forward clutter and signatures.
5. Rule engine attempts deterministic product extraction.
6. If needed, LangChain orchestrates OpenAI extraction into strict JSON schema.
7. Validation layer normalizes and verifies extracted rows.
8. Accepted rows are stored in PostgreSQL.
9. CSV exporter writes rows to output file.
10. Message is marked processed (label/tag) and metrics/logs are emitted.

## Processing States

- `received`
- `preprocessed`
- `parsed_rules`
- `parsed_llm`
- `validated`
- `persisted`
- `csv_exported`
- `completed`

## Required Metadata per Processed Email

- `message_id`
- `thread_id`
- sender email
- subject
- processed timestamp
- model/version and prompt version
- extraction confidence summary
- final status
