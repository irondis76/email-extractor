# Features and Modules

## 1) Feature List

### F-01 Email Ingestion
- Connect to Gmail API and read eligible emails.
- Support polling/push trigger and label/filter-based selection.
- Capture metadata: sender, subject, message/thread id, timestamps.

### F-02 Idempotent Processing
- Prevent duplicate processing for same `message_id`.
- Allow controlled reprocessing with versioning.

### F-03 Email Content Preprocessing
- Parse MIME and normalize body text (plain/HTML).
- Remove reply chains, disclaimers, and signatures when possible.
- Detect language and locale formatting hints.

### F-04 Intelligent Product Extraction
- Hybrid extraction (rules + LLM via LangChain/OpenAI).
- Parse single or multiple product entries from unstructured text.
- Extract fields:
  - `Product Id`
  - `Product Name`
  - `Product Description`
  - `Product Price`
  - `Product Quantity`
  - `Any Notes`

### F-05 Validation and Normalization
- Validate mandatory field combinations.
- Normalize quantity, currency, and numeric formats.
- Assign row status (`accepted`, `needs_review`, `rejected`).

### F-06 Confidence Scoring and Review Routing
- Compute per-field and row-level confidence.
- Route low-confidence rows to manual review queue.

### F-07 PostgreSQL Persistence
- Store raw/normalized email artifacts.
- Store extraction runs, rows, statuses, and corrections.
- Maintain audit history and lineage.

### F-08 CSV Generation
- Export processed rows to CSV with consistent schema.
- Support per-run and batch exports.
- Retry export on failures without data loss.

### F-09 Exception Handling and Retry
- Exponential backoff for transient integration failures.
- Dead-letter/retry queue for terminal failures.
- Reconciliation jobs for partial success states.

### F-10 Observability and Alerting
- Structured logs with `correlation_id` and `message_id`.
- Metrics for throughput, latency, extraction quality, and failures.
- Alerts for quota/auth failures and processing backlog.

### F-11 Security and Compliance
- Secure storage for OAuth and API keys.
- PII-safe logging and role-based DB access.
- Retention and deletion workflows for regulated data.

### F-12 Model Governance
- Track model version, prompt version, and token usage.
- Fallback model support.
- Guardrails against hallucinations via schema validation.

## 2) Module List

## A. Controllers

### `EmailIngestionController`
- Triggers ingestion pipeline (schedule/event).
- Handles start/stop/retry requests.

### `ReviewController`
- Exposes review queue operations.
- Accepts reviewer corrections.

### `ExportController`
- Triggers CSV exports and reconciliations.

## B. Services

### `EmailParserService`
- MIME parsing, subject decoding, sender extraction.

### `PreprocessingService`
- Cleans and normalizes incoming text.

### `ProductExtractionService`
- Orchestrates `RuleExtractor` and `LLMExtractor`.

### `ProductValidationService`
- Field validation, normalization, dedupe checks.

### `ConfidenceScoringService`
- Scores extraction certainty and review thresholds.

### `CsvExportService`
- Writes and manages CSV output artifacts.

### `AuditService`
- Logs business events and state transitions.

### `RetryService`
- Handles retry policy and delayed re-execution.

## C. Repositories

### `EmailRepository`
- CRUD for email metadata and processing markers.

### `ExtractionRunRepository`
- Persist extraction run lifecycle and model metadata.

### `ExtractedProductRepository`
- Persist normalized product rows and statuses.

### `ReviewRepository`
- Manage review tasks and correction records.

### `CsvExportRepository`
- Track exports and retry states.

### `FailureRepository`
- Store processing failures and dead-letter entries.

### `AuditRepository`
- Persist immutable audit events.

## D. Entities

### `EmailMessage`
- Canonical email metadata entity.

### `ExtractionRun`
- End-to-end attempt metadata and status.

### `ExtractedProduct`
- Product row with mapped fields and confidence.

### `ReviewTask`
- Manual review work item with reason and status.

### `ReviewCorrection`
- Before/after correction record.

### `CsvExport`
- Export artifact state and location.

### `ProcessingFailure`
- Error classification and retry metadata.

### `AuditEvent`
- Traceable event record for governance.

## E. Integrations

### `GmailClient`
- Gmail auth, fetch, and labeling/acknowledgment.

### `OpenAIClient`
- Model invocation with timeout/retry controls.

### `LangChainOrchestrator`
- Prompt composition, chain execution, parser integration.

### `PostgresClient`
- Connection pool and transaction boundaries.

### `StorageClient`
- Local/cloud file write/read for CSV artifacts.

## F. Use Cases

### `IngestEmailUseCase`
- Pull one message and initialize processing context.

### `ExtractProductsUseCase`
- Build candidates from rules + LLM.

### `ValidateProductsUseCase`
- Normalize and classify extracted rows.

### `PersistExtractionUseCase`
- Save email/run/rows atomically where possible.

### `ExportCsvUseCase`
- Generate CSV and update export state.

### `RouteToReviewUseCase`
- Create review tasks for low-confidence rows.

### `RetryFailedJobUseCase`
- Re-execute failed stages safely.

## G. Core / Shared Modules

### `ConfigModule`
- Environment-driven settings and feature toggles.

### `ExceptionModule`
- Typed errors and error-code taxonomy.

### `LoggingModule`
- Structured logging utilities.

### `MetricsModule`
- Counters/timers/gauges and exporter hooks.

### `SecurityModule`
- Secret access, redaction, and compliance helpers.

## 3) Optional Future Modules

1. Attachment OCR module for image/PDF-only product data.
2. Product catalog matching module with synonym intelligence.
3. Active-learning module using review corrections to improve extraction prompts/rules.
