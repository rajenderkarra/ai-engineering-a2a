from strands.models.openai import OpenAIModel

from agent2agent.config.settings import Settings, settings
from agent2agent.core.exceptions import ConfigurationError
from agent2agent.core.logging import get_logger, log_event

logger = get_logger(__name__)


def create_model(config: Settings | None = None) -> OpenAIModel:
    """Create the shared Groq-backed Strands model."""
    config = config or settings
    if not config.groq_api_key:
        raise ConfigurationError(
            "GROQ_API_KEY is required. Copy .env.example to .env and add your key."
        )

    log_event(
        logger,
        "Creating Groq LLM model",
        event="llm_request",
        provider="groq",
        model_id=config.groq_model_id,
        base_url=config.groq_base_url,
        status="initialized",
    )
    return OpenAIModel(
        client_args={
            "api_key": config.groq_api_key,
            "base_url": config.groq_base_url,
            "max_retries": 5,
        },
        model_id=config.groq_model_id,
        params={"extra_body": {"include_reasoning": False}},
    )
