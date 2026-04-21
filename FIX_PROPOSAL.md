# Example Fix Proposal (Paper Fix)

## Problem
The `/process` endpoint randomly returns 500 errors because the code intentionally simulates a downstream timeout.

## Proposed fix options
1. Add retries with exponential backoff for downstream requests.
2. Add timeout handling and circuit breaker pattern.
3. Return cached or degraded response instead of 500 where possible.
4. Add metrics and alerts on error rate.
5. Add integration tests for downstream failure scenarios.

## Example code direction
- Replace random failure simulation with a real client call wrapped in:
  - `try/except`
  - timeout
  - retry policy
  - structured logging
