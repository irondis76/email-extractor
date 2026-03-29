# Validation and Quality Rules

## Row Validity

A row is considered valid if:

1. It contains either `Product Id` or `Product Name`.
2. It contains a parsable `Product Quantity`.
3. `Product Price` is parsable when present.

## Field-Level Validation

### `Product Id`
- Max length configurable (default 128).
- Allowed chars configurable; log violations.

### `Product Name`
- Trim whitespace.
- Reject if only punctuation or stopwords.

### `Product Price`
- Normalize to numeric with scale 2-4 decimals.
- Reject malformed mixed formats (for example `12..33`).

### `Product Quantity`
- Parse integer by default; optional decimal quantities per product category.
- Apply max cap guardrail to detect likely parse errors.

## Duplicate Handling

1. Duplicate email detection by message id.
2. Duplicate product row detection within same email using normalized key:
   - `(product_id/product_name, quantity, price)`.
3. Duplicate rows may be merged or retained with dedupe flag based on configuration.

## Confidence Threshold Policy

1. `>= 0.90`: auto-accept.
2. `0.70 - 0.89`: accept with warning or review depending on sender trust tier.
3. `< 0.70`: mandatory manual review.

## Data Quality Audits

1. Daily anomaly checks (sudden quantity spikes, zero price rates, null rates).
2. Weekly sampling for manual quality verification.
3. Feedback loop to improve prompts/rules.
