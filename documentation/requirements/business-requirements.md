# Business Requirements

## Objective

Automate processing of customer emails containing product information so operations teams can avoid manual data entry and reduce turnaround time.

## Business Outcomes

1. Reduce manual product-order transcription effort by at least 80%.
2. Process incoming product emails within near-real-time targets.
3. Improve extraction accuracy for product fields across inconsistent formats.
4. Provide reliable CSV outputs and database persistence for downstream workflows.
5. Maintain complete auditability for every extracted value and correction.

## Stakeholders

- Operations team (primary users of CSV output)
- Sales/customer support teams
- Data and analytics consumers
- Engineering and DevOps teams
- Security/compliance stakeholders

## Success Metrics

- Extraction success rate (at least one valid product line): >= 98%
- Field-level precision/recall targets by field:
  - `Product Name`: >= 95% precision
  - `Product Quantity`: >= 97% precision
  - `Product Price`: >= 96% precision
  - `Product Id`: >= 93% precision
- End-to-end processing latency (P95): <= 2 minutes per email
- Failed email processing rate: <= 1%
- Duplicate-processing rate: 0% (idempotent)

## Scope

### In Scope

- Gmail mailbox polling or push subscription ingestion.
- Parsing sender email and subject line.
- Intelligent extraction of one or many product entries from unstructured email text.
- CSV generation per run/batch.
- PostgreSQL persistence for normalized product rows and processing logs.
- Error handling, retries, dead-letter handling, and manual review queue.

### Out of Scope (Phase 1)

- Full ERP order fulfillment.
- Payment processing.
- Non-email channels (WhatsApp, SMS, voice).
- OCR for image-only attachments (optional Phase 2).
