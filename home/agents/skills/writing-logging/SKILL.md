---
name: writing-logging
description: Writes, changes and reviews logging, including levels, what to log, message and field format, sensitive data, progress lines in loops and log output. Use when adding or reviewing log statements, setting up a logger, or deciding what to log. The per-request log line of an HTTP server is in the writing-http skill. Language style is in the writing-code, writing-python and writing-rust skills.
---

# Writing Logging

If a repo has its own logging conventions (docs/style-guide.md, a logger wrapper), read them first and follow them where they conflict.

## Choosing levels

- Use `error` when an operation failed and needs a person or a retry.
- Use `warn` for something unexpected that the code handled, such as a retry that worked or a fallback that was used.
- Use `info` for one line per significant event: start and stop of the process, a job done, a state change.
- Use `debug` for detail a developer needs, and run production at `info`.
- Log a failure once, where it is handled. Never log an error and then raise it again, because the same failure then appears at every layer.

## Choosing what to log

- Log at boundaries: process start and stop with the version, each job or request received, each outgoing call with its duration, each retry and each state change.
- Say in every event what happened, to which entity (by ID) and with what outcome.
- Never log every item of a loop at `info`. Log a progress line and a summary.
- Never log a successful, uneventful step that a later line already implies.

## Writing messages

- Write the message as a constant, lowercase phrase with no trailing period, and put the variable data in fields, so a search or a count by message finds every case: `log.info("order created", order_id=42)`, not `"created order 42"`.
- Name an event that is done in the past tense (`order created`) and a failure by what failed (`payment declined`).
- Start a progress line of a loop with `[001/999]`: the position from 1, zero-padded to the digit count of the total, a slash and the total, then a space. Write `[007/120] file imported` with the file in a field.

## Structuring output

- Write one JSON object per line in production, with `timestamp` (RFC 3339 UTC), `level` (lowercase), `message` and the fields.
- Write this text format for a local terminal: `2026-08-12 09:27:14 DEBUG petal.http.server:    request received`. Give every element a fixed width, so the columns line up on every line:
  - Timestamp: `YYYY-MM-DD HH:MM:SS` in UTC, 19 characters.
  - Level: upper case, padded on the right with spaces to 5 characters, so `INFO` and `WARN` get 1 space.
  - Logger name: cut to its first 20 characters, followed by `:`, then padded on the right with spaces to 22 characters.
  - Separator: one space between the timestamp, the level and the logger name, then the message.
- Name fields in `snake_case`, the same everywhere in one service, with units in the name: `duration_ms` as an integer.
- Put the request ID or job ID in every line of its work, through the logger's context, never by hand at each call.
- Log an error as `error` (its message) and `error_type` (its class), and add the stack trace only at `error` level.

## Protecting sensitive data

- Never log a password, token, API key, `Authorization` header, cookie, card number or personal data such as an email, phone number, address or government ID. Log an ID that points to the record.
- Never log a whole request body, response body or environment. Log the fields you need.
- Redact by field name in the logger's setup, so a new call cannot leak by mistake.
- Cut a user-supplied value to 200 characters, so one request cannot flood the log.

## Running logs

- Write to standard output, one line per event, and leave collection, rotation and retention to the platform. Never write log files or rotate them in the app.
- Configure the logger once, at the entry point. A library never configures the logger, it only logs through it.
- Read the level from the `LOG_LEVEL` environment variable, with `info` as the default.
- Log the effective settings at start, without secrets.
