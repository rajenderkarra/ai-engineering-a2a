# Logging

`agent2agent.core.logging` provides JSON structured logging, configurable levels, correlation IDs, payload truncation, redaction, and exception context.

## Event categories

- `llm_request` / `llm_response`: provider, model ID, agent name, status, duration, and token metadata when available.
- `tool_request` / `tool_response`: tool name, arguments, duration, and success.
- `a2a_request` / `a2a_response`: agent name and URL, message ID, task/streaming mode, duration, and task state/artifact metadata.

## Correlation IDs

Use `new_correlation_id()` or `set_correlation_id()` at a request boundary. `log_event()` automatically attaches the active context ID.

## Redaction

Keys including `api_key`, `authorization`, `password`, `passenger_name`, and `token` are replaced with `[REDACTED]`. Passenger names are also not included in flight tool request arguments. Strings longer than `LOG_PAYLOAD_LIMIT` are truncated.

## Example

```json
{
  "timestamp": "2026-12-29T13:00:00+00:00",
  "level": "INFO",
  "logger": "agent2agent.clients.a2a_client",
  "correlation_id": "b6e7ef...",
  "message": "A2A message response",
  "event": "a2a_response",
  "agent_name": "Weather Agent",
  "agent_url": "http://127.0.0.1:9001",
  "mode": "streaming",
  "success": true
}
```
