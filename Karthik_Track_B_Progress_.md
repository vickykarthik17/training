# Training record · Track B Integration

**Vikram Karthik**  
**Days 1–3** ·

## Day 1 · Production Python

- **Setup and quality checks** · WSL 2, uv, Python 3.12, Ruff formatting and linting, strict mypy and `make check`.
- **Types and data modelling** · Type annotations, type narrowing, dataclasses and immutability.
- **Validation and business rules** · Pydantic input validation, explicit error handling, money in minor units and timezone-aware datetimes.
- **Testing** · pytest assertions, behaviour and boundary tests, property-based testing with Hypothesis, mutation testing and test-driven development.

## Day 2 · HTTP, contracts and schemas

- **Python fundamentals** · JSON serialization and deserialization, collection choices and time complexity.
- **Advanced pytest** · Fixtures, parametrization, `monkeypatch`, `caplog`, `tmp_path` and diagnosing test discovery issues and failures.
- **HTTP** · Methods, headers, status codes, idempotency and machine-readable errors using RFC 9457.
- **API contracts** · Contract-first development with OpenAPI and YAML, JSON Schema and Pydantic validation, backward compatibility and semantic versioning.
- **API consumption** · Cursor pagination, caching, ETags, conditional requests and rate limits.

## Day 3 · Chapter 3 · Resilient Clients

- **3.1 Remote call outcomes** · Success, definite failure and unknown outcome. A timeout does not prove the server did not process a request.
- **3.2 Delivery guarantees** · At-most-once, at-least-once and exactly-once effect through idempotent processing.
- **3.3 Idempotency** · Safe repetition, idempotency keys and the difference between idempotent and non-idempotent operations.
- **3.4 Safe retries** · Retryable versus non-retryable errors, exponential backoff, jitter, retry limits, total deadlines and avoiding nested retry loops.
- **3.5 Deadlines and timeouts** · Connect, write, read and pool timeouts; `time.monotonic()`; deadline budgets and propagation to downstream services.
- **3.6 Circuit breakers** · CLOSED, OPEN and HALF-OPEN states, failure thresholds, recovery timeout and fail-fast behaviour.

**Chapter 3 status** · All six main resilience topics (3.1–3.6) have been covered. Exercises and short quizzes on outcomes, delivery guarantees, idempotency, retry classification, jitter, retry policy and circuit breakers were answered correctly. The final timeout/deadline quiz and one exponential-backoff calculation were not explicitly completed.

## Python testing topics in progress

- **Test doubles** · Difference between fakes, stubs and mocks.
- **`unittest.mock`** · Creating mocks, setting `return_value`, checking `call_count`, using `assert_called_once_with()` and configuring `side_effect` with sequences or functions.

**Current position** · Learning `side_effect`. The pending exercise is to predict the outputs when a mock has `side_effect = [404, 200, 500]` and is called three times.

## Remaining work

- Finish the `side_effect` exercise, then learn `patch()` and pytest patching.
- Practise choosing between fakes, stubs and mocks.
- Learn `httpx.MockTransport`.
- Cover Pydantic Settings, environment variables, `.env` files and secrets management.
- Cover structured logging, logging levels, JSON logs, request/correlation IDs and safe handling of secrets and personal data.
- Complete the resilient order-service client lab using `httpx`, `MockTransport`, Pydantic Settings and pytest, including timeouts, safe retries, backoff/jitter, idempotency keys and a circuit breaker.

**Overall progress** · Day 1 and Day 2 topics have been covered, with the initial Python project passing formatting, linting, type checks and one setup test. Day 3's six core resilience topics are covered; the related Python testing and integration practice is still in progress.
