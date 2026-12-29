from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from agent2agent.clients.a2a_client import A2AAgentClient


class Artifact:
    parts = [SimpleNamespace(root=SimpleNamespace(text="Response"))]


class Task:
    artifacts = [Artifact()]


class TextPart:
    def __init__(self):
        self.text = "Response"


@pytest.mark.asyncio
@pytest.mark.parametrize("streaming", [True, False])
async def test_send_message_streaming_and_sync(test_settings, streaming):
    http_client = MagicMock()
    card = SimpleNamespace(
        name="Test Agent",
        capabilities=SimpleNamespace(streaming=streaming),
    )
    resolver = SimpleNamespace(get_agent_card=AsyncMock(return_value=card))
    a2a_client = MagicMock()

    async def send_message(_message):
        yield Task()

    a2a_client.send_message = send_message
    factory = MagicMock()
    factory.create.return_value = a2a_client

    with (
        patch(
            "agent2agent.clients.a2a_client.A2ACardResolver",
            return_value=resolver,
        ),
        patch(
            "agent2agent.clients.a2a_client.ClientFactory",
            return_value=factory,
        ),
    ):
        client = A2AAgentClient(
            "http://test",
            "Test Agent",
            test_settings,
            httpx_client=http_client,
        )
        assert await client.send_message("Hello") == "Response"
