# Low-Level Architecture

## 1. Layer Mapping (Code Structure)

- `controllers`: ingress endpoints and scheduler triggers
- `services`: orchestration logic and business workflows
- `repositories`: DB interactions
- `entities`: domain models and state
- `integrations`: Gmail/OpenAI/file adapters
- `use_cases`: executable business operations
- `schemas`: request/response/data contracts

## 2. Core Use Cases

1. `IngestEmailUseCase`
2. `ExtractProductsUseCase`
3. `ValidateProductsUseCase`
4. `PersistExtractionUseCase`
5. `ExportCsvUseCase`
6. `RetryFailedJobUseCase`
7. `ReviewCorrectionUseCase`

## 3. Detailed Sequence (Per Email)

1. `EmailIngestionController` receives scheduled trigger.
2. `GmailClient` fetches next candidate message.
3. `EmailParserService` parses MIME and returns normalized text payload.
4. `ProductExtractionService` executes:
   - `RuleExtractor`
   - fallback/augment with `LLMExtractor` (LangChain chain)
5. `ProductValidationService` validates and normalizes fields.
6. `ExtractionRepository` persists email + product rows in DB transaction.
7. `CsvExportService` appends/creates CSV artifact.
8. `GmailClient` marks message processed (label or read state).
9. `AuditService` writes final processing event.

## 4. Domain Entities (Suggested)

1. `EmailMessage`
   - `id`, `message_id`, `thread_id`, `sender_email`, `subject`, `received_at`, `raw_ref`

2. `ExtractionRun`
   - `id`, `message_id`, `status`, `model_name`, `prompt_version`, `started_at`, `finished_at`

3. `ExtractedProduct`
   - `id`, `run_id`, `line_index`, `product_id`, `product_name`, `product_description`, `product_price`, `currency`, `product_quantity`, `notes`, `confidence`, `status`

4. `ReviewTask`
   - `id`, `product_row_id`, `reason`, `assigned_to`, `status`, `created_at`, `resolved_at`

5. `AuditEvent`
   - `id`, `correlation_id`, `event_type`, `payload_hash`, `created_at`

## 5. Database Design (Core Tables)

1. `emails`
2. `extraction_runs`
3. `extracted_products`
4. `review_tasks`
5. `review_corrections`
6. `csv_exports`
7. `audit_events`
8. `processing_failures`

Indexes:

- Unique: `emails.message_id`
- Composite: `extracted_products(run_id, line_index)`
- Search: `emails(sender_email, received_at)`
- Status indexes: `review_tasks(status)`, `processing_failures(status, created_at)`

## 6. LLM Integration Details

### 6.1 Prompt Contract

Input sections:

- sender metadata
- subject
- cleaned body chunks
- extraction rules summary

Output schema (strict JSON):

- array of product objects with all mapped fields
- optional field evidence snippets
- confidence scores

### 6.2 Guardrails

1. Max token and timeout constraints.
2. JSON schema parser validation.
3. Reject unsupported hallucinated fields.
4. Fallback to deterministic rules on parser failure.

## 7. Error Handling Design

Error categories:

1. `TRANSIENT_EXTERNAL` (retryable)
2. `PERMANENT_INPUT` (non-retryable, review)
3. `PERSISTENCE_FAILURE` (retry + durable staging)
4. `EXPORT_FAILURE` (retryable with reconciliation)
5. `AUTH_FAILURE` (operator action)

Each error stores:

- `error_code`
- stage
- stack/message summary
- retry_count
- next_retry_at

## 8. Configuration Matrix

Configurable parameters:

- Gmail poll interval, label filters
- sender allow/deny lists
- extraction confidence thresholds
- OpenAI model and fallback model
- chunk size and max email size
- retry policy per integration
- CSV path, naming strategy, rotation schedule

## 9. Observability (Low-Level)

Metrics:

- `emails_ingested_total`
- `email_processing_duration_ms`
- `rows_extracted_total`
- `rows_needing_review_total`
- `llm_calls_total`
- `llm_failures_total`
- `csv_export_failures_total`

Required log keys:

- `correlation_id`
- `message_id`
- `run_id`
- `stage`
- `status`
- `error_code`
