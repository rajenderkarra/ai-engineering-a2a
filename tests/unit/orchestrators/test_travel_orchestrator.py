from unittest.mock import AsyncMock

import pytest

from agent2agent.orchestrators.travel_orchestrator import TravelOrchestrator


@pytest.mark.asyncio
async def test_plan_trip(test_settings):
    orchestrator = TravelOrchestrator(test_settings)
    orchestrator.weather_client.send_message = AsyncMock(return_value="Sunny")
    orchestrator.flights_client.send_message = AsyncMock(return_value="Flight AE150")

    result = await orchestrator.plan_trip("Rome", "Paris", "Rome")

    assert result["weather"] == "Sunny"
    assert result["flights"] == "Flight AE150"
    assert "Rome" in orchestrator.format_summary(result)
