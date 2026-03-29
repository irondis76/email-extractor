# Extraction and Mapping Rules

## Rule Set Priority

1. Deterministic rules (regex, structured patterns) first.
2. LLM extraction second for ambiguous/unstructured segments.
3. Validation and reconciliation layer final.

## Input Sources and Priority

1. Email subject (high priority intent signal).
2. Email body main content.
3. Attachments (text/csv/pdf if parser available).
4. Sender history/context (optional feature).

## Field Mapping Rules

### `Product Id`

- Accept aliases: `product id`, `sku`, `item code`, `part no`, `pid`.
- Pattern hints: alphanumeric tokens with separators (`-`, `_`, `/`).
- If conflicting values appear, prefer value nearest known label token.

### `Product Name`

- Accept aliases: `name`, `item`, `product`, `title`.
- Should preserve user-provided casing but trim surrounding punctuation.

### `Product Description`

- Capture free text details not fitting name.
- May include dimensions/specifications.

### `Product Price`

- Accept symbols and ISO currencies (`$`, `₹`, `€`, `USD`, `INR`, etc.).
- Normalize to decimal + optional currency code.
- If currency missing, infer from sender default profile if configured.

### `Product Quantity`

- Accept aliases: `qty`, `quantity`, `units`, `pcs`, `pieces`.
- Numeric normalization shall support integers and locale separators.
- Reject negative values; zero allowed only when explicitly configured.

### `Any Notes`

- Capture residual instructions (`urgent`, `gift wrap`, `ship by`, custom remarks).

## Multi-Row Detection Rules

System shall split product rows when any of these are detected:

1. Bullet/numbered lists.
2. Table-like rows using commas/tabs/pipes.
3. Repeating label groups.
4. Delimiters (`;`, line breaks with distinct product tokens).

## Ambiguity Resolution

1. If one value maps to multiple candidate fields, score by nearby label, unit type, and historical sender patterns.
2. If confidence below threshold, move row to `needs_review`.
3. Never silently invent missing critical values.

## Language and Format Robustness

1. Handle mixed casing, punctuation noise, emojis, and misspellings.
2. Handle multilingual text where model supports it.
3. Normalize unicode confusables (smart quotes, non-breaking spaces, unicode currency symbols).
