# High-Level Architecture

## 1. Purpose

Define the top-level architecture for the email-to-product extraction monolithic application.

## 2. Architectural Style

- **Monolithic application** with layered boundaries.
- **Asynchronous job processing** inside the monolith for resilience and throughput.
- **Hybrid AI + rule engine** for extraction quality.

## 3. Context View

External systems:

1. Gmail API (email source)
2. OpenAI API (LLM extraction via LangChain)
3. PostgreSQL (system of record)
4. File storage/local disk/cloud bucket (CSV output)
5. Monitoring/alerting stack (logs, metrics, traces)

## 4. Logical Components

1. **Ingress Controller**
   - Schedules polling or receives push events.
   - Creates processing jobs.

2. **Email Integration Module**
   - Gmail auth, message fetch, MIME parsing.
   - Marks/labels processed messages.

3. **Preprocessing Module**
   - Content cleanup, quote removal, language/locale normalization.

4. **Extraction Orchestrator**
   - Runs deterministic rules first.
   - Invokes LangChain/OpenAI for ambiguous input.
   - Merges and ranks candidate rows.

5. **Validation & Normalization Module**
   - Field-level checks, confidence scoring, dedupe.
   - Determines `accepted`, `needs_review`, `rejected`.

6. **Persistence Module**
   - Writes email metadata, extracted rows, audit trail to PostgreSQL.

7. **CSV Export Module**
   - Creates batch/per-email CSV files.
   - Tracks export status and retries.

8. **Review Queue Module**
   - Stores low-confidence/invalid rows for human correction.

9. **Observability Module**
   - Structured logs, metrics, failure alerts.

## 5. High-Level Data Flow

1. Read email from Gmail.
2. Parse subject/body and metadata.
3. Extract products (`Product Id`, `Product Name`, `Product Description`, `Product Price`, `Product Quantity`, `Any Notes`).
4. Validate and normalize rows.
5. Persist rows and processing state in PostgreSQL.
6. Generate CSV.
7. Update status/labels and emit metrics.

## 6. Reliability Model

- At-least-once ingestion with idempotent processing by `message_id`.
- Retry policies for Gmail/OpenAI/Postgres/CSV writer.
- Dead-letter pathway for terminal failures.
- Reconciliation jobs for partial completion states.

## 7. Security Model (High-Level)

- Secret management for OAuth and API keys.
- Least privilege scopes/roles.
- TLS for external integrations.
- PII masking in logs.

## 8. Deployment Model

- Single deployable Python service.
- Optional worker pool processes within same codebase.
- PostgreSQL as managed or self-hosted service.
- Scheduled cron/queue trigger for ingestion.
