# Architecture

## Components

- `agents`: builds named Strands `Agent` instances.
- `tools`: defines `@tool` functions and preserves demo data.
- `skills`: declares A2A agent-card skill metadata.
- `servers`: wraps agents in `A2AServer` and owns HTTP startup.
- `models`: creates the shared Groq-backed `OpenAIModel`.
- `clients`: discovers cards and sends messages to arbitrary A2A agents.
- `orchestrators`: coordinates weather and flight agents without using an LLM.
- `core`: shared JSON logging and custom exceptions.
- `utils`: extracts text artifacts from A2A task responses.
- `config`: typed environment settings and shared constants.

## Dependency direction

```mermaid
flowchart TD
    Example --> Orchestrator
    Orchestrator --> A2AClient
    A2AClient --> ResponseParser
    Servers --> Agents
    Servers --> Skills
    Agents --> ModelFactory
    Agents --> Tools
    ModelFactory --> Settings
    Tools --> Core
```

Business modules depend on settings and core infrastructure, while server and client entry points remain thin composition roots.
