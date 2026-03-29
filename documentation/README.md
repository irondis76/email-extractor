# Documentation

This folder contains detailed specification documents for the email ingestion and product extraction application.

## Structure

- requirements
  - Business, functional, non-functional, and technical requirements.
- rules
  - Deterministic and AI-assisted extraction, validation, and compliance rules.
- flows
  - End-to-end process flows, exception flows, and operational state transitions.
- architecture
  - High-level and low-level architecture documents.
- tests
  - Test strategy and detailed test cases.

## Primary Goal

Ingest inbound emails (for example via Gmail API), interpret sender and subject intelligently, extract product records (`Product Id`, `Product Name`, `Product Description`, `Product Price`, `Product Quantity`, `Any Notes`) from highly variable customer input, produce a CSV, and persist structured records into PostgreSQL with strong resilience and auditability.

## Architecture Documents

- [architecture/high-level-architecture.md](architecture/high-level-architecture.md)
- [architecture/low-level-architecture.md](architecture/low-level-architecture.md)

## Test Documents

- [tests/test-strategy.md](tests/test-strategy.md)
- [tests/test-cases-functional.md](tests/test-cases-functional.md)
- [tests/test-cases-non-functional.md](tests/test-cases-non-functional.md)

## Feature and Module Catalog

- [requirements/features-and-modules.md](requirements/features-and-modules.md)
