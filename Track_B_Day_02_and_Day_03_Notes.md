# Track B Notes: Day 2 and Day 3
## Simple, practical explanations

These notes explain the main ideas in everyday language, with small examples. The goal is not to memorize definitions. The goal is to understand what can go wrong when two services communicate and how to build software that handles those situations safely.

---

# Day 2: HTTP, Contracts and Schemas

## 1. The big picture

Imagine your application is ordering food from a restaurant.

- Your application is the **client**.
- The restaurant's system is the **server**.
- Your order is the **request**.
- The restaurant's reply is the **response**.
- The rules both sides agree to follow are the **API contract**.

An integration works properly when both sides agree on the format and meaning of the messages they exchange.

A common source of bugs is not the Python code itself. It is the client expecting one thing while the server sends something different.

## 2. JSON: what it can and cannot represent

JSON is a common format for sending data between applications. It supports strings, numbers, booleans, arrays, objects and `null`.

But JSON does not have special types for money, dates or raw bytes.

### Money

Avoid sending money as a floating-point number:

```json
{"amount": 19.99}
```

Floating-point calculations can produce tiny precision errors. A safer approach is to send the amount in the smallest currency unit:

```json
{
  "amount_minor": 1999,
  "currency": "INR"
}
```

That means ₹19.99.

### Dates and times

Send a clear ISO 8601 timestamp with a timezone offset:

```json
{"created_at": "2026-12-01T09:30:00+05:30"}
```

The `+05:30` tells the receiver which timezone offset applies. A timestamp without an offset can be ambiguous.

### Large numbers

Some systems, including JavaScript-based systems, cannot represent every very large integer precisely. If a number is an identifier rather than something you calculate with, consider sending it as a string.

### Other things to watch

- JSON has no native bytes type. Encode binary data, for example as Base64, and document that clearly.
- `NaN` and infinity are not valid JSON values.
- Duplicate object keys can be interpreted differently by parsers. Refuse them when the data is important.
- Never assume the receiver will interpret a value exactly as Python does.

## 3. Choose the right Python collection

Use a collection based on what you need to do with the data.

| Need | Collection | Example |
|---|---|---|
| Keep items in order and access by position | `list` or `tuple` | Order items |
| Check membership repeatedly | `set` or `frozenset` | Allowed user IDs |
| Look up a value using a key | `dict` | User ID to user details |
| Add/remove items at both ends | `collections.deque` | A queue |
| Count repeated values | `collections.Counter` | Count product orders |
| Keep retrieving the smallest item | `heapq` | Priority queue |

A practical performance warning:

```python
if user_id in user_ids:
    ...
```

If `user_ids` is a list, Python may have to scan through the list. If you perform that check many times, use a set when the data and requirements allow it.

- List membership: typically O(n).
- Set membership: typically O(1) on average.

Big-O describes how the amount of work grows as the data grows.

## 4. pytest tools you should know

pytest helps us check that our code behaves as expected.

### Fixtures

A fixture prepares something a test needs, such as a fake service or a temporary file.

```python
import pytest

@pytest.fixture
def sample_user():
    return {"name": "Alex", "active": True}

def test_user_is_active(sample_user):
    assert sample_user["active"] is True
```

pytest creates the fixture and passes it into the test.

### Parametrization

Use parametrization when the same rule must be tested with several inputs.

```python
import pytest

@pytest.mark.parametrize(
    "number, expected",
    [(2, 4), (3, 9), (4, 16)],
)
def test_square(number, expected):
    assert number * number == expected
```

Instead of writing three separate tests, one test runs with three sets of data.

### monkeypatch

`monkeypatch` temporarily changes something during a test, such as an environment variable or a function. pytest restores it after the test.

```python
def test_grace_period(monkeypatch):
    monkeypatch.setenv("REMINDER_GRACE_DAYS", "5")
    # Call the function that reads this environment variable.
```

### tmp_path

`tmp_path` gives a test its own temporary directory. Use it when testing file reading or writing. You do not need to create permanent test files in your project.

### caplog

`caplog` captures log messages so you can check that your code logged the expected information.

```python
def test_warning_is_logged(caplog):
    ...
```

### Why use these tools?

They help tests stay independent and repeatable. A good test should not depend on your personal machine, a real production service or a file left behind by another test.

## 5. HTTP request and response

An HTTP request usually contains:

1. **Method**: what action the client wants.
2. **URL/path**: which resource it wants.
3. **Headers**: extra information about the request.
4. **Body**: data being sent, when needed.

Example:

```http
POST /orders HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>

{"item_id": "book-12", "quantity": 1}
```

The server sends back a response containing a status code, headers and possibly a body.

### Common HTTP methods

| Method | Meaning | Usually idempotent? |
|---|---|---|
| `GET` | Read a resource | Yes |
| `POST` | Submit or create something | Not necessarily |
| `PUT` | Replace a resource | Yes |
| `PATCH` | Partially update a resource | Depends on the operation |
| `DELETE` | Delete a resource | Yes |

**Idempotent** means repeating the same request has the same intended final effect as doing it once. For example, setting a profile name to `"Sam"` repeatedly leaves the name as `"Sam"`.

Do not assume every `POST` is safe to repeat. Creating an order twice may create two orders.

## 6. HTTP status codes

Status codes tell the client the broad result of its request.

| Code | Meaning | Simple interpretation |
|---|---|---|
| `200` | OK | Request succeeded |
| `201` | Created | A resource was created |
| `204` | No Content | Succeeded, with no response body |
| `400` | Bad Request | Request is malformed or invalid |
| `401` | Unauthorized | Authentication is missing or invalid |
| `403` | Forbidden | Caller is not allowed |
| `404` | Not Found | Resource does not exist |
| `409` | Conflict | Request conflicts with current state |
| `422` | Unprocessable Content | Input is understood but cannot be processed |
| `429` | Too Many Requests | Rate limit reached |
| `500` | Internal Server Error | Server encountered an error |
| `502` | Bad Gateway | Gateway received a bad upstream response |
| `503` | Service Unavailable | Service is temporarily unavailable |
| `504` | Gateway Timeout | Upstream did not respond in time |

Important: a status code is not the entire story. The client may also need response headers and the response body.

## 7. Headers

Headers carry additional information about a request or response.

Examples:

```http
Content-Type: application/json
Accept: application/json
Authorization: Bearer <token>
Retry-After: 7
ETag: "order-version-12"
```

- `Content-Type`: what format the message body uses.
- `Accept`: what format the client can receive.
- `Authorization`: credentials or proof of identity.
- `Retry-After`: how long the client should wait before trying again.
- `ETag`: a version identifier for a resource representation.

Header names are case-insensitive. `Content-Type` and `content-type` refer to the same header.

## 8. API contracts: agree before building

An API contract is the written agreement between a client and a server.

It should describe:

- available paths and methods;
- required path, query and header parameters;
- request body shape;
- successful response shape;
- possible error responses;
- authentication requirements;
- important constraints and examples.

Think of it as a shared instruction manual. The client and server should both follow it.

### OpenAPI

OpenAPI is a standard format for describing HTTP APIs. It can describe endpoints, parameters, request bodies, responses and schemas.

A tiny example:

```yaml
paths:
  /orders/{order_id}:
    get:
      summary: Get an order
      parameters:
        - name: order_id
          in: path
          required: true
          schema:
            type: string
      responses:
        "200":
          description: Order found
        "404":
          description: Order not found
```

This describes the API. It does not automatically guarantee that the running server follows the description. We still need contract checks or tests.

## 9. JSON Schema and Pydantic

These tools help define and validate the shape of data.

- **JSON Schema** describes what valid JSON should look like.
- **Pydantic** validates incoming data in Python and gives us typed Python objects.

Example:

```python
from pydantic import BaseModel, Field

class CreateOrder(BaseModel):
    item_id: str
    quantity: int = Field(gt=0)
```

This says:
- `item_id` must be a string.
- `quantity` must be an integer greater than zero.

Validation is important at system boundaries because external data should not be trusted automatically.

A schema cannot express every business rule. For example, "a customer cannot order more than their account limit" may require application logic or a database check.

## 10. Backward compatibility and versioning

Imagine a mobile app was built using your API six months ago. If you change the API today, that older app may stop working.

A change is usually **backward compatible** when existing clients can continue to work without changing.

Usually safe:
- Adding an optional response field, if clients tolerate unknown fields.
- Adding a new endpoint.
- Adding a new optional request field with a sensible default.

Potentially breaking:
- Renaming or removing a field.
- Changing a field's type.
- Making an optional field required.
- Changing the meaning of an existing field.
- Removing an endpoint or changing its behaviour.

Semantic versioning commonly uses:

`MAJOR.MINOR.PATCH`

- **MAJOR**: incompatible change.
- **MINOR**: new backward-compatible functionality.
- **PATCH**: backward-compatible bug fix.

The exact versioning policy depends on the project, but the key habit is to think about existing callers before changing a contract.

## 11. Pagination

If an API has thousands of orders, returning all of them in one response is inefficient.

Pagination returns a smaller batch at a time.

A cursor-based example:

```json
{
  "items": [{"id": "ord-1"}, {"id": "ord-2"}],
  "next_cursor": "eyJvZmZzZXQiOjJ9"
}
```

The client sends the cursor to request the next page.

Why use a cursor?
- It can work better when records are added while the user is paging.
- It avoids relying only on page numbers or offsets.
- The cursor can represent the position in a stable ordering.

The client should stop when there is no next cursor.

## 12. Caching and ETags

Caching avoids downloading the same unchanged data repeatedly.

An **ETag** is a version marker for a resource.

Example flow:

1. Client requests an order.
2. Server responds with the order and `ETag: "v1"`.
3. Later, client sends `If-None-Match: "v1"`.
4. If the order has not changed, the server can respond `304 Not Modified`.
5. The client reuses its cached copy.

This saves bandwidth and work.

Do not use a cached value forever without considering freshness and invalidation.

## 13. Rate limits

A server may limit how many requests a client can make in a time period.

When the client receives `429 Too Many Requests`, it should respect `Retry-After` when provided rather than immediately sending more requests.

Rate limits protect services from overload and help share capacity fairly.

## Day 2: remember these points

- JSON is a data format, not a complete business contract.
- Use integer minor units for money and timezone-aware timestamps for instants.
- Choose collections based on how you access the data.
- Use pytest fixtures, parametrization and test helpers to make tests repeatable.
- HTTP methods, status codes and headers all carry meaning.
- OpenAPI describes the API; tests check whether the implementation follows it.
- Schemas validate structure, while business rules may need application logic.
- Think about existing clients before changing an API.
- Pagination, caching and rate limits help APIs work efficiently at scale.

---

# Day 3: Resilient Clients

## 1. The big picture

A network call is not like calling a normal Python function.

When you call a local function, you usually get its result or an exception. When you call another service over a network, many things can happen:

- the service may process the request successfully;
- the service may reject or fail the request;
- the service may process the request, but the response may never reach you.

A resilient client is designed to handle these problems without creating extra damage.

## 2. Three possible outcomes

A remote call has three possible outcomes.

### Success

The server processed the request and the client received a successful response.

### Definite failure

The client knows the operation did not succeed. For example, the server clearly rejected invalid input.

### Unknown outcome

The client does not know whether the server processed the request.

Example: you pay online. The payment service processes the payment, but the response gets lost. Your app sees a timeout.

The timeout does **not** prove the payment failed. It only proves the client did not receive the response in time.

What should the client do?
- Check the payment status.
- Retry using the same idempotency key, if the API supports it safely.
- Reconcile the result later if necessary.

Never treat every timeout as proof that nothing happened.

## 3. Delivery guarantees

These terms describe how often work may be processed.

### At-most-once

The work happens zero or one time.

- No duplicate processing.
- But the work might never happen.

### At-least-once

The work happens one or more times.

- Retrying helps avoid losing work.
- But the same work may happen more than once.

### Exactly-once effect

The goal is that the final business effect happens once, even if requests are delivered more than once.

A common way to achieve this is:
- retry when appropriate;
- use an idempotency key;
- make the server process repeated requests safely.

It is more accurate to talk about an exactly-once **effect** than to claim the network delivers a request exactly once.

## 4. Idempotency

An operation is idempotent when repeating it produces the same final effect as doing it once.

### Idempotent example

```python
account.balance = 500
```

Run it once or ten times. The final balance is still 500.

### Not idempotent

```python
account.balance += 500
```

Run it ten times and the balance increases ten times.

### Idempotency keys

An idempotency key identifies one particular user action.

Example:

```http
POST /payments
Idempotency-Key: payment-attempt-abc123
```

If the client retries the same payment because it did not receive a response, it must reuse the same key.

The server can recognize that key and return the original result rather than charging again.

Important:
- Same user action, same key.
- A genuinely new user action, new key.
- Do not generate a fresh key for every retry.

## 5. Safe retries

A retry means trying the same operation again after a failure.

Retries are useful for temporary problems, but they can make an outage worse if used carelessly.

### Errors that may be retryable

- Connection failures.
- Timeouts, when repeating the operation is safe.
- `502`, `503` and `504`.
- `429`, while respecting `Retry-After`.
- Some temporary database transaction errors, such as serialization failures.

### Errors that usually should not be retried automatically

- `400`: bad request.
- `401`: authentication problem.
- `403`: permission problem.
- `404`: resource not found.
- `422`: invalid input.
- A non-idempotent operation without a safe deduplication mechanism.

The exact policy depends on the API. Do not blindly retry every error.

## 6. Exponential backoff

If a service is struggling, retrying every millisecond makes the situation worse.

Exponential backoff increases the wait between attempts.

Formula:

```python
delay = base * (2 ** (attempt - 1))
```

Suppose the base delay is one second:

| Attempt | Delay |
|---|---:|
| 1 | 1 second |
| 2 | 2 seconds |
| 3 | 4 seconds |
| 4 | 8 seconds |
| 5 | 16 seconds |

In real systems, use a maximum cap so the delay does not grow forever.

For example, with a cap of 10 seconds, the sequence becomes 1, 2, 4, 8, 10, 10...

## 7. Jitter

Imagine thousands of clients all fail at the same time. If they all retry after exactly two seconds, they may hit the service together again.

That creates a traffic spike called a **thundering herd**.

Jitter adds randomness to retry delays.

With full jitter, choose a random wait between zero and the calculated backoff limit.

For example, if the current backoff limit is 8 seconds, the actual wait might be 2.4 seconds, 6.1 seconds or 0.8 seconds.

The purpose is to spread retries out instead of making every client retry together.

## 8. Retry limits and ownership

A safe retry policy needs more than a delay formula.

Set:
- a maximum number of attempts;
- a maximum delay;
- a total time budget;
- rules for which errors can be retried;
- respect for `Retry-After`.

Also, avoid having every layer retry independently.

Imagine:
- frontend retries 3 times;
- backend retries 3 times;
- database wrapper retries 3 times.

The downstream service could receive up to 27 attempts for one original action.

Choose a clear place to own retries and make the total attempt budget understandable.

## 9. Timeouts versus deadlines

These two ideas are related but different.

### Timeout

A timeout limits how long one operation can take.

Examples:
- connect timeout;
- write timeout;
- read timeout;
- connection-pool timeout.

### Deadline

A deadline limits the total time allowed for the whole operation, including retries and downstream calls.

Example:

Your order request has a total budget of 20 seconds.

- Order service uses 4 seconds.
- Payment service uses 6 seconds.
- 10 seconds remain for the database and response.

Do not give every downstream service a fresh 20-second budget. Pass along the remaining time.

### `time.monotonic()`

Use `time.monotonic()` to measure elapsed time and calculate deadlines.

It is designed for measuring durations and is not affected by changes to the computer's wall clock.

```python
import time

started = time.monotonic()
# perform work
elapsed = time.monotonic() - started
```

For a deadline, calculate the end point once and repeatedly check how much time remains.

## 10. Circuit breakers

A circuit breaker protects your application when another service is repeatedly failing.

Think of an electrical circuit breaker. When too much current flows, it opens the circuit to protect the system.

A software circuit breaker has three states.

### CLOSED

- Requests are allowed.
- The breaker watches for failures.
- If failures cross the configured threshold, it opens.

### OPEN

- Requests are rejected quickly.
- The client does not keep sending requests to a service that is already struggling.
- The breaker waits for a recovery period.

### HALF-OPEN

- After the wait, a small number of test requests are allowed.
- If they succeed, the breaker closes.
- If they fail, the breaker opens again.

A circuit breaker should usually count service-availability failures such as timeouts and `503` responses. It should not normally count client mistakes such as `400` or `401`.

If you use a fallback, be honest about it. For example, do not tell a user that an OTP was sent if the SMS provider call failed.

A small learning implementation is useful for understanding the states. A production implementation also needs concurrency protection and careful control of how many half-open test calls are allowed.

## 11. Putting the ideas together

Imagine a client sends a payment request.

1. It creates one idempotency key for that payment action.
2. It starts a total deadline.
3. It sends the request with sensible connection, write and read timeouts.
4. If it receives a temporary failure, it checks whether retrying is safe.
5. It waits using exponential backoff with jitter.
6. It retries with the **same** idempotency key.
7. It stops when the attempt limit or total deadline is reached.
8. If the service keeps failing, the circuit breaker opens and prevents more calls for a while.
9. If the outcome is unknown, the client checks the payment status instead of assuming failure.

That is the foundation of a resilient client.

---

# Python testing topics currently being learned

These are practical tools that help us test network clients without calling real external services.

## 12. Test doubles: fake, stub and mock

A test double is a replacement for a real dependency during a test.

Suppose your code sends an SMS. You do not want every test to send a real message.

### Fake

A fake is a small working replacement that remembers what happened.

```python
class FakeSMS:
    def __init__(self):
        self.messages = []

    def send(self, phone, message):
        self.messages.append((phone, message))
```

The fake stores messages in memory instead of sending them.

### Stub

A stub gives a predefined answer.

```python
class PaymentStub:
    def charge(self, amount):
        return "SUCCESS"
```

It is useful when your test needs a predictable response.

### Mock

A mock lets you check how your code interacted with a dependency.

```python
from unittest.mock import Mock

sms = Mock()
sms.send.return_value = True

result = sms.send("9999999999", "Your OTP is 123456")

assert result is True
sms.send.assert_called_once_with(
    "9999999999",
    "Your OTP is 123456",
)
```

Use:
- a fake when you need a small working replacement;
- a stub when you need a fixed answer;
- a mock when you need to verify an interaction.

## 13. `unittest.mock`: return_value and call_count

`Mock()` creates an object whose methods can be controlled and inspected.

```python
from unittest.mock import Mock

api = Mock()
api.get.return_value = 100

print(api.get())  # 100
print(api.get())  # 100
print(api.get.call_count)  # 2
```

- `return_value` defines what a mock call returns.
- `call_count` tells you how many times it was called.
- `assert_called_once_with(...)` checks that it was called exactly once with the expected arguments.

## 14. `side_effect`

`side_effect` lets a mock behave differently on successive calls, or run a function when called.

### A sequence of results

```python
from unittest.mock import Mock

api = Mock()
api.get.side_effect = [404, 200, 500]

print(api.get())  # 404
print(api.get())  # 200
print(api.get())  # 500
```

Each call consumes the next item in the list.

A sequence can also contain exceptions:

```python
api.get.side_effect = [
    TimeoutError("Network error"),
    200,
]
```

The first call raises a timeout. The second returns 200.

### A custom function

```python
def check_payment(amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    return "SUCCESS"

payment = Mock()
payment.charge.side_effect = check_payment

print(payment.charge(500))  # SUCCESS
```

This is useful when you want the mock to follow a little bit of logic.

---

# Quick revision checklist

Use this list to check your understanding.

## Day 2

- [ ] I can explain why money should be sent as integer minor units.
- [ ] I know why timestamps should include timezone information.
- [ ] I can choose between a list, set, dictionary and deque.
- [ ] I understand fixtures, parametrization, `monkeypatch`, `tmp_path` and `caplog`.
- [ ] I can explain HTTP methods, status codes and headers.
- [ ] I can describe what an API contract and OpenAPI document are.
- [ ] I understand what JSON Schema and Pydantic validate.
- [ ] I can identify breaking API changes.
- [ ] I can explain cursor pagination, ETags and rate limits.

## Day 3

- [ ] I know the difference between success, definite failure and unknown outcome.
- [ ] I can explain at-most-once and at-least-once.
- [ ] I understand idempotency and why retries reuse the same key.
- [ ] I can identify errors that may or may not be retried.
- [ ] I can calculate exponential backoff and explain jitter.
- [ ] I understand retry limits and total deadlines.
- [ ] I can explain timeout versus deadline.
- [ ] I can describe CLOSED, OPEN and HALF-OPEN circuit breaker states.
- [ ] I can explain the difference between a fake, stub and mock.
- [ ] I understand `return_value`, `call_count` and `side_effect`.

## Still to learn in the current practical section

- `patch()` and pytest patching.
- `httpx.MockTransport`.
- Pydantic Settings, environment variables, `.env` files and secrets.
- Structured logging, request IDs and correlation IDs.
- The resilient order-service client lab.

---

**Learning reminder:** Understand the reason behind each rule. For example, do not just memorize "reuse the idempotency key". Understand that the key tells the server, "This is the same payment action I already asked you to perform." That is what makes the rule useful.
