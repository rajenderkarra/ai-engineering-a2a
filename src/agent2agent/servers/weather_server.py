from strands.multiagent.a2a import A2AServer

from agent2agent.agents.weather_agent import create_weather_agent
from agent2agent.config.settings import settings
from agent2agent.core.logging import get_logger
from agent2agent.skills.weather_skills import WEATHER_SKILLS

logger = get_logger(__name__)


def create_weather_server() -> A2AServer:
    # A2AServer wraps a Strands Agent and serves the agent card and JSON-RPC endpoints.
    return A2AServer(
        agent=create_weather_agent(),
        host=settings.weather_agent_host,
        port=settings.weather_agent_port,
        skills=WEATHER_SKILLS,
        version="1.0.0",
        enable_a2a_compliant_streaming=True,
    )


if __name__ == "__main__":
    server = create_weather_server()
    print(
        f"Weather Agent A2A server starting on "
        f"http://{settings.weather_agent_host}:{settings.weather_agent_port}"
    )
    server.serve()
