# Day 01 - Production Python

## Learned

- Production-ready code should be typed, deterministic, readable,
  explicit about failures and tested at boundaries.
- Ruff checks formatting and code quality, Mypy checks types,
  and Pytest verifies application behaviour.
- Type annotations improve readability and help detect errors
  before execution.
- NewType, Enum, TypedDict, Literal and Protocol help improve type safety and code maintainability.
- Frozen dataclasses prevent accidental field reassignment,while slots restrict unnecessary attributes.
- Mutable default arguments can unintentionally share data between function calls.
- Monetary values should be represented using integer minor
  units to avoid floating-point precision issues.
- Time durations can be represented using integer milliseconds
  for accurate and predictable calculations.
- UTC timestamps and injected clocks improve consistency
  and testability.
- Separating business logic from external dependencies makes
  functions easier to test.
- Custom exceptions help identify and handle specific failures.
- Behaviour testing, boundary testing, property-based testing
  and mutation testing improve software reliability.

### Floating-Point Experiments

| Expression | Expected Result | Python Result |
|---|---|---|
| 0.1 + 0.2 | 0.3 | 0.30000000000000004 |
| round(2.675, 2) | 2.68 | 2.67 |
| 0.1 * 3 == 0.3 | True | False |

These results occur because binary floating-point numbers
cannot represent most decimal fractions exactly. Small
representation errors can affect arithmetic, rounding and
equality comparisons.

## Surprised

- Python does not automatically enforce type annotations
  at runtime.
- Boolean values are subclasses of integers, meaning True
  can be accepted where an integer is expected.
- A frozen dataclass can still contain mutable objects.
- A shallow copy shares references to nested objects.
- Floating-point calculations can produce unexpected results
  even for simple arithmetic operations.
- All automated checks can pass while business logic errors
  still exist.
- FakeClock allows time-dependent functionality to be tested
  without actually waiting.

## Still unclear

- How to decide between dataclasses, TypedDict and Pydantic
  models in large production applications.
- How to ensure complete immutability when dealing with
  complex nested data structures.
- How to identify all meaningful boundary cases while
  designing automated tests.
- How to balance strict type checking, runtime validation
  and application performance.
- How effectively mutation testing can identify weaknesses
  in a large test suite.