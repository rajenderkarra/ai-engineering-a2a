from strands import Agent

from agent2agent.models.llm_factory import create_model
from agent2agent.tools.flight_tools import book_flight, search_flights


def create_flights_agent() -> Agent:
    """Construct the Flights Agent independently of server startup."""
    # Agent: combines the LLM, system prompt, search tool, and booking tool.
    return Agent(
        model=create_model(),
        name="Flights Agent",
        description="Searches for flights between cities and handles bookings.",
        system_prompt=(
            "You are a helpful flight booking assistant. Use search_flights to find "
            "available flights between cities, and book_flight to make reservations. "
            "Be concise and provide clear flight options."
        ),
        tools=[search_flights, book_flight],
        callback_handler=None,
    )
