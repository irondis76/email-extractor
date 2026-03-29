# Non-Functional Test Cases

## A. Performance and Scalability

### TC-NF-001 (P0)
**Title:** Throughput baseline load test  
**Workload:** 30 emails/minute for 30 minutes  
**Expected:** No queue buildup beyond threshold; success rate within SLA.

### TC-NF-002 (P0)
**Title:** P95 latency test  
**Workload:** Mixed structured/unstructured emails  
**Expected:** P95 end-to-end <= 120 seconds.

### TC-NF-003 (P1)
**Title:** Burst handling test  
**Workload:** 10x normal traffic for 5 minutes  
**Expected:** Backpressure engaged; no data loss.

## B. Reliability and Recovery

### TC-NF-010 (P0)
**Title:** Gmail outage resilience  
**Expected:** Retries + alerting + graceful degradation.

### TC-NF-011 (P0)
**Title:** OpenAI timeout/failure resilience  
**Expected:** Fallback model or fallback deterministic extraction.

### TC-NF-012 (P0)
**Title:** Database failover/restart handling  
**Expected:** Recovery without permanent data corruption.

### TC-NF-013 (P1)
**Title:** Reconciler recovers pending CSV exports  
**Expected:** All pending exports eventually completed.

## C. Security

### TC-NF-020 (P0)
**Title:** Secret leakage guard test  
**Expected:** Logs contain no raw OAuth tokens or API keys.

### TC-NF-021 (P1)
**Title:** SQL injection hardening  
**Expected:** Malicious payloads neutralized by parameterized queries.

### TC-NF-022 (P1)
**Title:** Access control validation  
**Expected:** DB users limited by role; unauthorized actions blocked.

## D. Data Quality and Model Governance

### TC-NF-030 (P0)
**Title:** Hallucination resistance test  
**Input:** Emails without product data  
**Expected:** No fabricated rows; route to review/unstructured class.

### TC-NF-031 (P1)
**Title:** Prompt version traceability  
**Expected:** Each extraction run stores prompt/model metadata.

### TC-NF-032 (P1)
**Title:** Confidence calibration drift test  
**Expected:** Alerts when confidence distribution shifts unexpectedly.

## E. Operability

### TC-NF-040 (P1)
**Title:** Structured logging completeness  
**Expected:** Required keys (`correlation_id`, `message_id`, `stage`, `status`) always present.

### TC-NF-041 (P2)
**Title:** Dashboard and alert verification  
**Expected:** Alerts trigger under configured failure thresholds.

### TC-NF-042 (P2)
**Title:** Audit trail completeness  
**Expected:** Every state transition and correction is queryable.
