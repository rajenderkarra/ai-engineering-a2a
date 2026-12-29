from agent2agent.clients.a2a_client import A2AAgentClient
from agent2agent.config.settings import Settings, settings


class TravelOrchestrator:
    """Protocol-based orchestrator that combines responses from two A2A agents."""

    def __init__(self, config: Settings | None = None) -> None:
        self.config = config or settings
        self.weather_client = A2AAgentClient(
            self.config.weather_agent_url,
            "Weather Agent",
            self.config,
        )
        self.flights_client = A2AAgentClient(
            self.config.flights_agent_url,
            "Flights Agent",
            self.config,
        )

    async def plan_trip(self, city: str, origin: str, destination: str) -> dict[str, str]:
        weather = await self.weather_client.send_message(f"What is the weather in {city}?")
        flights = await self.flights_client.send_message(
            f"Search flights from {origin} to {destination}"
        )
        return {
            "destination": city,
            "weather": weather.strip(),
            "origin": origin,
            "flights": flights.strip(),
        }

    def format_summary(self, summary: dict[str, str]) -> str:
        return (
            "=" * 60
            + "\n  Trip Summary\n"
            + "=" * 60
            + f"\n\nDestination: {summary['destination']}"
            + f"\nWeather: {summary['weather']}"
            + f"\n\nFlights ({summary['origin']} → {summary['destination']}):"
            + f"\n{summary['flights']}"
        )
