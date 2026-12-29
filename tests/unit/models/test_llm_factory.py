import pytest

from agent2agent.config.settings import Settings
from agent2agent.core.exceptions import ConfigurationError
from agent2agent.models.llm_factory import create_model


def test_create_model(test_settings):
    model = create_model(test_settings)
    assert model is not None


def test_missing_api_key():
    with pytest.raises(ConfigurationError):
        create_model(Settings(groq_api_key=""))
