# Functional Test Cases

## Legend

- Priority: P0 (critical), P1 (high), P2 (medium)
- Type: U (unit), C (component), I (integration), E2E (system)

## A. Ingestion and Parsing

### TC-F-001 (P0, I)
**Title:** Ingest unread Gmail message successfully  
**Preconditions:** Valid OAuth token, target label configured  
**Steps:** Trigger ingestion run  
**Expected:** Email metadata persisted; status progresses to `received` then `preprocessed`.

### TC-F-002 (P0, U)
**Title:** Parse sender email and subject correctly  
**Input:** RFC-compliant headers with display name + address  
**Expected:** `sender_email` extracted canonicalized; `subject` decoded.

### TC-F-003 (P1, U)
**Title:** HTML-only email body converted to normalized text  
**Expected:** Main content retained; script/style stripped.

### TC-F-004 (P1, U)
**Title:** Reply chain and signature trimming  
**Expected:** Latest customer content preserved; old thread reduced.

## B. Extraction and Mapping

### TC-F-010 (P0, I)
**Title:** Single product extraction from structured email  
**Input:** Subject with product intent + labeled fields in body  
**Expected:** Exactly 1 row with correct mapping for all required fields.

### TC-F-011 (P0, I)
**Title:** Multiple products extraction from bullet list  
**Expected:** N rows created; order preserved by line index.

### TC-F-012 (P0, I)
**Title:** Multiple products extraction from table-like plain text  
**Expected:** Correct row split and column mapping.

### TC-F-013 (P1, C)
**Title:** Alias mapping (`sku`, `item code`, `qty`)  
**Expected:** Aliases map to canonical fields.

### TC-F-014 (P1, C)
**Title:** Free-form narrative extraction with LLM fallback  
**Expected:** Valid product rows returned with confidence and evidence snippets.

### TC-F-015 (P1, C)
**Title:** Subject-intent prioritization  
**Expected:** Subject cues influence extraction strategy selection.

## C. Validation and Normalization

### TC-F-020 (P0, U)
**Title:** Quantity normalization with locale variants  
**Input:** `1,000`, `1.000`, `1 000` in different locale contexts  
**Expected:** Correct canonical quantity or review-required flag when ambiguous.

### TC-F-021 (P0, U)
**Title:** Price normalization and currency detection  
**Input:** `$12.50`, `INR 1,250.00`, `€12,50`  
**Expected:** Canonical numeric + currency code.

### TC-F-022 (P0, U)
**Title:** Mandatory field validation  
**Expected:** Rows missing both `Product Id` and `Product Name` are rejected/reviewed.

### TC-F-023 (P1, U)
**Title:** Duplicate row detection inside same email  
**Expected:** Dedupe flags applied per policy.

## D. Persistence and CSV

### TC-F-030 (P0, I)
**Title:** Transactional persistence of extraction run and rows  
**Expected:** Consistent DB state with foreign key integrity.

### TC-F-031 (P0, I)
**Title:** CSV generation for accepted rows  
**Expected:** File created with exact schema/ordering and row count.

### TC-F-032 (P1, I)
**Title:** Partial success state (DB success, CSV failure)  
**Expected:** Status `persisted_pending_export`; retry job created.

## E. Idempotency and Reprocessing

### TC-F-040 (P0, I)
**Title:** Duplicate email ingestion by same `message_id`  
**Expected:** Second attempt skipped without duplicate rows.

### TC-F-041 (P1, I)
**Title:** Explicit reprocess request  
**Expected:** New extraction version linked to same message; audit trail preserved.

## F. Review Workflow

### TC-F-050 (P0, I)
**Title:** Low-confidence row routed to review queue  
**Expected:** Review task created with reason and context snippets.

### TC-F-051 (P1, I)
**Title:** Reviewer correction persisted with history  
**Expected:** Old/new values, editor, and timestamp captured.

## G. Exception Functional Cases

### TC-F-060 (P0, C)
**Title:** LLM returns invalid JSON  
**Expected:** Parser error handled; fallback path executed; run not crashed.

### TC-F-061 (P0, C)
**Title:** Gmail transient API error  
**Expected:** Retry with backoff; no message loss.

### TC-F-062 (P1, C)
**Title:** Postgres transient error during write  
**Expected:** Retries or durable staging fallback based on policy.
