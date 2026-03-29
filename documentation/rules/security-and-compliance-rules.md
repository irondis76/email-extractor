# Security and Compliance Rules

## Gmail Access Rules

1. Request minimal Gmail scopes needed for read and label update.
2. Token refresh failures shall trigger secure re-auth flow.
3. Do not log full OAuth tokens.

## OpenAI / LangChain Rules

1. Prompt input must be bounded by size limits.
2. Redact sensitive personal data when not required for extraction.
3. Enforce structured output schema with strict parser.
4. Record prompt and response hashes for audit (without leaking sensitive payloads in logs).

## Postgres Rules

1. Use parameterized queries only.
2. Separate DB roles for read, write, migration, and admin.
3. Encrypt backups and verify restore procedure periodically.

## PII and Logging Rules

1. Mask sender email in operational logs (store full value only in secured data tables).
2. Do not log full email body at info level.
3. Use correlation ids for traceability.
