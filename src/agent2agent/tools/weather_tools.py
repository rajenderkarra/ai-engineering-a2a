import time

from strands import tool

from agent2agent.core.exceptions import ToolExecutionError
from agent2agent.core.logging import get_logger, log_event

logger = get_logger(__name__)

# --- Fake Weather Data ---------------------------------------------------
# In a real app this would call a weather API.
# Here we use a dictionary for demo purposes.
FAKE_WEATHER = {
    "london": "15°C, cloudy with occasional rain",
    "paris": "18°C, sunny with light breeze",
    "tokyo": "22°C, humid and partly cloudy",
    "new york": "12°C, windy and cool",
    "dubai": "38°C, hot and sunny",
    "sydney": "20°C, mild and clear",
    "cancun": "30°C, tropical and sunny",
    "rome": "24°C, warm and sunny",
    "bangkok": "33°C, hot and humid",
    "reykjavik": "5°C, cold and overcast",
}


@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city.

    Args:
        city: Name of the city to get weather for.

    Returns:
        A string describing the current weather conditions.
    """
    started = time.perf_counter()
    log_event(
        logger,
        "Weather tool request",
        event="tool_request",
        tool_name="get_weather",
        arguments={"city": city},
    )
    try:
        # Normalize input: strip whitespace, lowercase for dictionary lookup
        result = FAKE_WEATHER.get(city.strip().lower())
        if result:
            response = f"Weather in {city}: {result}"
        else:
            # If city not found, tell the user what cities are available
            response = (
                f"No weather data available for '{city}'. "
                f"Available cities: {', '.join(FAKE_WEATHER.keys())}"
            )
        log_event(
            logger,
            "Weather tool response",
            event="tool_response",
            tool_name="get_weather",
            duration_ms=round((time.perf_counter() - started) * 1000, 3),
            success=True,
            result=response,
        )
        return response
    except Exception as exc:
        log_event(
            logger,
            "Weather tool failed",
            level=40,
            event="tool_response",
            tool_name="get_weather",
            success=False,
        )
        raise ToolExecutionError("Failed to execute get_weather") from exc
