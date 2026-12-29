import pytest

from agent2agent.config.settings import Settings


@pytest.fixture
def test_settings() -> Settings:
    return Settings(
        groq_api_key="test-key",
        weather_agent_url="http://127.0.0.1:9001",
        flights_agent_url="http://127.0.0.1:9002",
    )
