---
name: writing-http
description: Writes, changes and reviews HTTP servers, HTTP clients and request handlers, including endpoint design, status codes, error responses, validation, authentication, timeouts, retries and shutdown. Use when building or reviewing a REST or JSON API, a route or handler, middleware, a webhook receiver, or code that sends HTTP requests. General logging rules are in the writing-logging skill. Language style is in the writing-code, writing-python and writing-rust skills.
---

# Writing HTTP

## Designing endpoints

- Name URLs with plural nouns in lowercase kebab-case: `/v1/leave-requests/42`. Put the verb in the method, never in the path.
- Prefix every route with a major version, `/v1`. Add `/v2` only for a breaking change.
- Use GET to read.
- Use POST to create or run an action.
- Use PUT to replace.
- Use PATCH to change some fields.
- Use DELETE to remove.
- Make GET, PUT and DELETE idempotent, and make GET never change state.
- Accept an `Idempotency-Key` header on every POST that creates or charges something, so a retried request never creates a second record or charge. Store the first response for 24 hours and return it again for the same key.
- Paginate every list with a cursor: `?limit=50&cursor=<opaque>`. Default `limit` 50, maximum 100. Return the next cursor in the body, never an offset, because offset pages skip or repeat rows when data changes and get slow on large tables.
- Name JSON fields in the same case everywhere in one API, `snake_case` by default. Send dates as RFC 3339 UTC strings, such as `2026-12-21T09:30:00Z`.

## Choosing status codes

Never write a raw status code such as `200` or `400` in code. Use the named constant from the HTTP library, or define one, because a name reads at a glance and a number does not.

| Code     | Use for                                                              |
| -------- | -------------------------------------------------------------------- |
| 200      | Success with a body.                                                 |
| 201      | Created. Send a `Location` header with the new URL.                  |
| 202      | Accepted for later processing. Return a URL to poll.                 |
| 204      | Success with no body, such as a DELETE.                              |
| 400      | Malformed request: bad JSON, wrong type, missing required header.    |
| 401      | Missing or invalid credentials. Send `WWW-Authenticate`.             |
| 403      | Valid credentials without permission.                                |
| 404      | Resource does not exist, or the caller must not know it exists.      |
| 405      | Method not allowed. Send `Allow`.                                    |
| 409      | Conflict with current state, such as a duplicate or a stale version. |
| 413      | Body larger than the limit.                                          |
| 415      | Unsupported `Content-Type`.                                          |
| 422      | Well-formed request whose values fail validation.                    |
| 429      | Rate limit hit. Send `Retry-After` in seconds.                       |
| 500      | Bug or unexpected failure on the server.                             |
| 502, 504 | Upstream returned garbage, or timed out.                             |
| 503      | Overloaded or shutting down. Send `Retry-After`.                     |

## Handling requests

- Validate at the boundary. Parse headers, path, query and body into typed values before any logic runs, and pass only the typed values inward. Reject a body whose `Content-Type` is not `application/json` with 415.
- Return every error as `application/problem+json` (RFC 9457) with `type`, `title`, `status` and `detail`. Add an `errors` array of `{pointer, message}` for field failures.
- Never put a stack trace, SQL, file path or internal hostname in a response. Log it with the request ID and return a generic `detail`.
- Give every request an ID: use the incoming `X-Request-ID` if it is a valid UUID, else generate one. Return it in the response and put it in every log line.
- Write the handler so it only parses, calls one function and maps the result to a response. Keep business logic out of handlers and out of any HTTP type.

## Making requests

- Create one client per process and reuse it, so connections are pooled. Never create a client per request.
- Set a connect timeout of 5 seconds and a total timeout of 30 seconds on every request. Never send a request with no timeout.
- Retry only network errors, 408, 429, 502, 503 and 504. Never retry another 4xx.
- Retry only idempotent methods, or a POST that carries an `Idempotency-Key`.
- Retry at most 3 times, waiting `random(0, min(30, 0.5 * 2^attempt))` seconds (full jitter). When the response has `Retry-After`, wait that long instead.
- Check the status before reading the body, and read the body only on the status you expect.
- Close every response body, and stream bodies over 10 MiB instead of loading them into memory.
- Send credentials in the `Authorization` header, never in the URL, because URLs are logged.
- Pass the caller's remaining deadline to downstream calls, so a slow chain stops at the first caller's limit.

## Keeping a server reliable

- Serve `/livez` and `/readyz`. `/livez` answers 200 whenever the process runs and checks no dependency. `/readyz` answers 200 only when the dependencies are reachable, and 503 while starting or shutting down.
- Set server timeouts: 10 seconds to read headers, 30 seconds to read the body, 60 seconds to write the response, 120 seconds idle. They stop slow or stalled clients from holding connections open.
- On SIGTERM, fail `/readyz` so the load balancer stops sending traffic, keep `/livez` at 200 so the orchestrator does not kill the process, stop accepting connections, wait up to 30 seconds for in-flight requests, then exit.
- Log one structured line per request: method, route pattern (not the raw path), status, duration in milliseconds and request ID.
- Return 503 with `Retry-After` when a queue or pool is full, instead of letting requests pile up.
