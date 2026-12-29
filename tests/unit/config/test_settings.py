import pytest
from pydantic import ValidationError

from agent2agent.config.settings import Settings


def test_settings_defaults():
    config = Settings(groq_api_key="test")
    assert config.weather_agent_port == 9001
    assert config.flights_agent_port == 9002
    assert config.groq_model_id == "openai/gpt-oss-120b"


def test_invalid_port():
    with pytest.raises(ValidationError):
        Settings(groq_api_key="test", weather_agent_port=70000)


def test_invalid_log_level():
    with pytest.raises(ValidationError):
        Settings(groq_api_key="test", log_level="TRACE")
