# A2A Protocol Flow

## Discovery

The client sends `GET /.well-known/agent-card.json` through `A2ACardResolver`. The card identifies the agent name, URL, capabilities, and skills.

## Message

The client creates:

- `Message(role=Role.user, kind="message")`
- one or more `Part(TextPart(text=...))`
- a unique `message_id`

## JSON-RPC

The A2A SDK maps `client.send_message(message)` to the appropriate JSON-RPC `message/send` or streaming request. Applications should not construct JSON-RPC envelopes manually.

## Streaming versus synchronous

The client reads `card.capabilities.streaming` and configures `ClientConfig(streaming=...)`. It iterates over `send_message()` events in both modes. Intermediate messages are skipped; task artifacts containing text are retained.

## Tasks and artifacts

Strands A2A servers expose processed responses as tasks. The final task contains artifacts, and each artifact contains text parts. `extract_task_text` unwraps SDK `Part.root` values and joins text in artifact order.

```mermaid
sequenceDiagram
    participant C as Orchestrator
    participant W as Weather Agent
    C->>W: GET agent card
    W-->>C: AgentCard with skills
    C->>W: Message/send
    W->>W: Agent calls get_weather
    W-->>C: Task with text artifact
```
