import time
from uuid import uuid4

import httpx
from a2a.client import A2ACardResolver, ClientConfig, ClientFactory
from a2a.types import Message, Part, Role, TextPart

from agent2agent.config.settings import Settings, settings
from agent2agent.core.exceptions import (
    A2ACommunicationError,
    AgentConnectionError,
    AgentDiscoveryError,
)
from agent2agent.core.logging import get_logger, log_event
from agent2agent.utils.response_parser import extract_task_text

logger = get_logger(__name__)


class A2AAgentClient:
    """Reusable protocol client for independently deployed A2A agents."""

    def __init__(
        self,
        base_url: str,
        agent_name: str,
        config: Settings | None = None,
        httpx_client: httpx.AsyncClient | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.agent_name = agent_name
        self.config = config or settings
        self._provided_client = httpx_client

    @staticmethod
    def make_message(text: str) -> Message:
        """Construct an A2A user message with a text part."""
        return Message(
            kind="message",
            role=Role.user,
            parts=[Part(TextPart(kind="text", text=text))],
            message_id=uuid4().hex,
        )

    async def send_message(self, text: str) -> str:
        started = time.perf_counter()
        message = self.make_message(text)
        owns_client = self._provided_client is None
        client_http = self._provided_client or httpx.AsyncClient(
            timeout=self.config.a2a_client_timeout
        )

        try:
            resolver = A2ACardResolver(httpx_client=client_http, base_url=self.base_url)
            log_event(
                logger,
                "Discovering A2A agent",
                event="a2a_request",
                agent_name=self.agent_name,
                agent_url=self.base_url,
                message_id=message.message_id,
            )
            try:
                card = await resolver.get_agent_card()
            except (httpx.HTTPError, httpx.TimeoutException) as exc:
                raise AgentDiscoveryError(
                    f"Could not discover agent card at {self.base_url}"
                ) from exc

            use_streaming = bool(card.capabilities and card.capabilities.streaming)
            mode = "streaming" if use_streaming else "sync"
            log_event(
                logger,
                "A2A agent discovered",
                event="a2a_response",
                agent_name=card.name,
                agent_url=self.base_url,
                message_id=message.message_id,
                mode=mode,
                success=True,
            )

            config = ClientConfig(httpx_client=client_http, streaming=use_streaming)
            client = ClientFactory(config).create(card)
            final_text = ""
            try:
                async for event in client.send_message(message):
                    if isinstance(event, Message):
                        continue
                    try:
                        final_text = extract_task_text(event)
                    except Exception:
                        continue
            except (httpx.HTTPError, httpx.TimeoutException) as exc:
                raise AgentConnectionError(
                    f"Could not communicate with {self.agent_name} at {self.base_url}"
                ) from exc

            if not final_text:
                raise A2ACommunicationError(f"{self.agent_name} returned no task artifacts")

            log_event(
                logger,
                "A2A message response",
                event="a2a_response",
                agent_name=card.name,
                agent_url=self.base_url,
                message_id=message.message_id,
                mode=mode,
                duration_ms=round((time.perf_counter() - started) * 1000, 3),
                success=True,
                result=final_text,
            )
            return final_text
        finally:
            if owns_client:
                await client_http.aclose()
