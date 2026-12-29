from strands.multiagent.a2a import A2AServer

from agent2agent.agents.flights_agent import create_flights_agent
from agent2agent.config.settings import settings
from agent2agent.core.logging import get_logger
from agent2agent.skills.flight_skills import FLIGHTS_SKILLS

logger = get_logger(__name__)


def create_flights_server() -> A2AServer:
    # A2AServer wraps a Strands Agent and serves the agent card and JSON-RPC endpoints.
    return A2AServer(
        agent=create_flights_agent(),
        host=settings.flights_agent_host,
        port=settings.flights_agent_port,
        skills=FLIGHTS_SKILLS,
        version="1.0.0",
        enable_a2a_compliant_streaming=True,
    )


if __name__ == "__main__":
    server = create_flights_server()
    print(
        f"Flights Agent A2A server starting on "
        f"http://{settings.flights_agent_host}:{settings.flights_agent_port}"
    )
    server.serve()
