# Non-Functional and Technical Requirements

## Performance

1. Throughput target: minimum 30 emails/minute baseline.
2. P95 end-to-end per-email latency: <= 120 seconds.
3. Backpressure support for burst traffic.

## Availability and Reliability

1. Service availability target: 99.5% monthly.
2. All external calls (Gmail/OpenAI/Postgres) shall use retry with exponential backoff + jitter.
3. Failed terminal events shall be routed to dead-letter storage/queue.

## Security

1. OAuth tokens and API keys shall be stored in secure secret management.
2. Data in transit shall use TLS.
3. Sensitive fields and logs shall be masked where required.
4. Principle of least privilege for Gmail scopes and DB roles.

## Compliance and Privacy

1. Retention policy shall be configurable (raw payload, parsed payload, logs).
2. Right-to-delete workflow shall support deleting identifiable customer email data.
3. Audit logs shall be immutable and retained per policy.

## Maintainability

1. Layered architecture shall separate controllers, services, repositories, entities, and integrations.
2. Prompt templates and parsing rules shall be versioned.
3. Business rules shall be externally configurable where feasible.

## Scalability

1. Horizontal scaling for worker processes.
2. Queue-based processing recommended for workload isolation.
3. DB schema shall support indexing by `message_id`, sender, status, and timestamps.

## Model Governance

1. Every LLM call shall record model name, prompt template version, and token usage.
2. Model fallback chain shall be configurable (primary model, backup model).
3. Hallucination control via schema-constrained output and post-validation.
