from strands import Agent

from agent2agent.models.llm_factory import create_model
from agent2agent.tools.weather_tools import get_weather


def create_weather_agent() -> Agent:
    """Construct the Weather Agent independently of server startup."""
    # Agent: combines the LLM, system prompt, and registered tool.
    return Agent(
        model=create_model(),
        name="Weather Agent",
        description="Provides current weather information for cities around the world.",
        system_prompt=(
            "You are a helpful weather assistant. Use the get_weather tool to look up "
            "weather conditions for any city the user asks about. Be concise and friendly."
        ),
        tools=[get_weather],
        callback_handler=None,
    )
