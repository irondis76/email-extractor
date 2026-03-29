# Test Strategy

## 1. Test Objectives

1. Verify extraction correctness for single and multi-product emails.
2. Verify robust handling of malformed/unstructured customer emails.
3. Verify reliability across Gmail, OpenAI, Postgres, and CSV dependencies.
4. Verify no data loss across retries and partial failures.

## 2. Test Levels

1. **Unit Tests**
   - Parsers, normalizers, validation rules, dedupe logic.

2. **Component Tests**
   - Gmail client adapter, LLM extractor adapter, repository layer, CSV writer.

3. **Integration Tests**
   - End-to-end within local stack: mocked Gmail/OpenAI + real Postgres test DB.

4. **System/E2E Tests**
   - Near-prod staging with external APIs (or high-fidelity simulators).

5. **Non-Functional Tests**
   - Performance, resilience, security, and recovery tests.

## 3. Test Data Design

Data buckets:

1. Clean structured emails.
2. Semi-structured list/table emails.
3. Free-form narratives.
4. Multilingual and locale variant emails.
5. Noisy content (reply chains, signatures, disclaimers).
6. Adversarial edge cases (ambiguous numeric formats, conflicting fields).

## 4. Entry and Exit Criteria

Entry:

- Core modules implemented.
- DB migrations applied in test environment.
- Seed test fixtures available.

Exit:

- 100% pass on P0/P1 functional tests.
- No open critical defects.
- Performance and resilience thresholds met.

## 5. Automation and CI

1. Unit/component tests on every commit.
2. Integration suite on PR and nightly builds.
3. Regression and non-functional suites nightly/weekly.
4. Test reports include coverage, flaky test detection, and trend lines.
