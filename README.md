# ai-engineering-a2a

A modular, public learning reference for the Agent-to-Agent (A2A) protocol. It uses Strands Agents, the A2A SDK, Groq through an OpenAI-compatible API, HTTPX, and async Python.

Two specialized agents run as independent HTTP servers:

- **Weather Agent** (`:9001`) uses a `get_weather` tool.
- **Flights Agent** (`:9002`) uses `search_flights` and `book_flight` tools.
- **Travel Orchestrator** discovers both agent cards and combines their responses.

## Learning objectives

- Understand agent cards, skills, discovery, JSON-RPC messages, tasks, and artifacts.
- Compare streaming and synchronous A2A communication.
- Separate agent construction, tools, skills, server startup, client logic, and orchestration.
- Apply centralized configuration, logging, redaction, and typed exceptions.

## Architecture

```mermaid
flowchart LR
    O[Travel Orchestrator] -->|A2A discovery + message/send| W[Weather Agent :9001]
    O -->|A2A discovery + message/send| F[Flights Agent :9002]
    W -->|Strands Agent| G[Groq OpenAI-compatible API]
    F -->|Strands Agent| G
```

The orchestrator is protocol-only; it does not call an LLM. The agents use Strands `Agent`, `OpenAIModel`, and A2A-compatible streaming.

## Directory structure

```text
src/agent2agent/
  agents/       Strands agent construction
  clients/      reusable A2A discovery and message client
  config/       typed settings and constants
  core/         logging and exceptions
  examples/     runnable travel planning example
  models/       Groq/OpenAI model factory
  orchestrators/travel orchestration
  servers/      A2A server entry points
  skills/       agent-card skill metadata
  tools/        weather and flight tools
  utils/        reusable response parsing
```

## Installation

```bash
cd ai-engineering-a2a
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e ".[dev]"
copy .env.example .env
```

Set `GROQ_API_KEY` in `.env`. The model defaults to `openai/gpt-oss-120b` and Groq's OpenAI-compatible endpoint.

## Configuration

Configuration is centralized in `agent2agent.config.settings` using Pydantic Settings and python-dotenv.

| Variable | Default | Purpose |
|---|---|---|
| `GROQ_API_KEY` | required | Groq credential |
| `GROQ_MODEL_ID` | `openai/gpt-oss-120b` | Model ID |
| `GROQ_BASE_URL` | `https://api.groq.com/openai/v1` | OpenAI-compatible base URL |
| `WEATHER_AGENT_HOST` / `PORT` | `127.0.0.1` / `9001` | Weather server |
| `FLIGHTS_AGENT_HOST` / `PORT` | `127.0.0.1` / `9002` | Flights server |
| `WEATHER_AGENT_URL` / `FLIGHTS_AGENT_URL` | localhost URLs | Orchestrator targets |
| `A2A_CLIENT_TIMEOUT` | `300` | HTTP timeout in seconds |
| `LOG_LEVEL` | `INFO` | Logging threshold |
| `LOG_FORMAT` | `json` | Structured JSON logs |

## Running

Start the servers in separate terminals:

```bash
python -m agent2agent.servers.weather_server
python -m agent2agent.servers.flights_server
```

Verify discovery:

```bash
curl http://127.0.0.1:9001/.well-known/agent-card.json
curl http://127.0.0.1:9002/.well-known/agent-card.json
```

Run the orchestrator:

```bash
python -m agent2agent.examples.travel_planning
python -m agent2agent.examples.travel_planning "Rome" "Paris" "Rome"
```

## A2A protocol

The client fetches `/.well-known/agent-card.json`, inspects the advertised skills and streaming capability, creates a client with `ClientFactory`, and sends a `Message` containing a `TextPart`. Servers return tasks containing artifacts. Streaming mode processes SSE events; sync mode receives the final task directly.

See [A2A protocol flow](docs/a2a-protocol-flow.md) and [architecture](docs/architecture.md).

## Logging and security

All components use the shared JSON logger. Payloads are optionally truncated, API keys and authorization values are redacted, passenger names are omitted from flight tool request logs, and correlation IDs are propagated. See [logging](docs/logging.md).

LLM callbacks are not assumed to expose fields that the installed SDK does not provide. Model construction and tool/A2A boundaries log supported metadata explicitly.

## Testing

```bash
python -m pytest tests -q
python -m pytest tests --cov=agent2agent --cov-report=term-missing
python -m ruff check src tests
python -m ruff format --check src tests
```

Tests mock external agents and models. No live network calls or real API keys are required.

## Troubleshooting

- **Missing API key:** copy `.env.example` to `.env` and set `GROQ_API_KEY`.
- **Agent unavailable:** confirm both server processes and URLs.
- **Agent card 404:** verify the server is running and use `/.well-known/agent-card.json`.
- **No artifacts:** check Groq model availability and the server log for model/tool errors.
- **Timeout:** increase `A2A_CLIENT_TIMEOUT`.

## Future extensions

Add real weather and flight providers, persistent bookings, push notifications, authentication, distributed tracing, multi-agent task delegation, and additional agent cards.
