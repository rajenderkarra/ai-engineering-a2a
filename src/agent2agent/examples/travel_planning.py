import asyncio
import sys

from agent2agent.orchestrators.travel_orchestrator import TravelOrchestrator


async def main(city: str, origin: str, destination: str) -> dict[str, str]:
    orchestrator = TravelOrchestrator()
    summary = await orchestrator.plan_trip(city, origin, destination)
    print(orchestrator.format_summary(summary))
    return summary


if __name__ == "__main__":
    if len(sys.argv) == 4:
        asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3]))
    else:
        asyncio.run(main("London", "New York", "London"))
