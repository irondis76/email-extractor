# Functional Requirements

## FR-1 Email Ingestion

1. System shall connect to Gmail API using OAuth2 service/account user consent flow.
2. System shall ingest unread or labeled target emails from a configured mailbox/folder.
3. System shall support configurable filters (sender domain allowlist, subject keywords, labels, date ranges).
4. System shall store source metadata: message id, thread id, sender, recipients, subject, timestamp, snippet, and raw payload reference.

## FR-2 Idempotency and De-duplication

1. System shall treat Gmail `message_id` (or RFC `Message-ID`) as idempotency key.
2. System shall not process the same email twice unless explicit reprocess action is requested.
3. Reprocessing shall version extracted outputs while preserving original history.

## FR-3 Preprocessing

1. System shall decode MIME parts and normalize text (UTF-8 where possible).
2. System shall strip quoted reply chains/signatures where confidence is high.
3. System shall detect language and normalize locale formats (decimal separators, currency symbols, units).
4. System shall handle plain text and HTML bodies.

## FR-4 Extraction and Mapping

1. System shall extract sender email and subject as primary features.
2. System shall infer intent from subject and content using hybrid parsing:
   - Rule-based extraction patterns (regex, keyword maps, dictionary aliases).
   - LLM-based structured extraction via LangChain + OpenAI model.
3. System shall map extracted values into fields:
   - `Product Id`
   - `Product Name`
   - `Product Description`
   - `Product Price`
   - `Product Quantity`
   - `Any Notes`
4. System shall support one-to-many extraction (single email producing multiple product rows).
5. System shall produce per-field confidence scores and extraction source (rule/LLM/derived/default).

## FR-5 Validation and Normalization

1. System shall normalize currency and numeric formats into canonical values.
2. System shall validate required field combinations:
   - Minimum valid product row: `Product Name` OR `Product Id`, plus `Product Quantity`.
3. System shall flag uncertain rows for manual review when confidence thresholds are not met.
4. System shall perform product-id/product-name fuzzy matching against optional product catalog.

## FR-6 Persistence

1. System shall persist raw email metadata and extraction results in PostgreSQL.
2. System shall persist row-level status (`accepted`, `needs_review`, `rejected`).
3. System shall maintain lineage from CSV row to email message and model run.

## FR-7 CSV Output

1. System shall generate CSV files containing extracted product rows.
2. CSV columns shall include all mapped fields plus metadata (`message_id`, `processed_at`, `confidence`).
3. System shall support daily batch files and on-demand per-message file generation.
4. CSV export failures shall not lose DB state; retries shall be supported.

## FR-8 Review and Corrections

1. System shall provide a review queue for low-confidence or invalid rows.
2. System shall allow corrected values to be saved and linked to original extraction.
3. System shall store correction reason, editor, timestamp, and previous value.

## FR-9 Observability and Reporting

1. System shall emit structured logs for each processing stage.
2. System shall emit metrics: ingestion count, success/failure, extraction confidence distribution, retry counts.
3. System shall support alerting for sustained failures or API quota exhaustion.
