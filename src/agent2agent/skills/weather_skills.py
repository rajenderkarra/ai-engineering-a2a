from a2a.types import AgentSkill

WEATHER_SKILLS = [
    AgentSkill(
        id="get_weather",
        name="Get Weather",
        description=(
            "Returns current weather conditions (temperature, sky, wind) "
            "for a given city. Supports: London, Paris, Tokyo, New York, "
            "Dubai, Sydney, Cancun, Rome, Bangkok, Reykjavik."
        ),
        tags=["weather", "temperature", "forecast", "travel"],
        examples=[
            "What is the weather in London?",
            "How hot is it in Dubai right now?",
            "Tell me the weather conditions in Tokyo",
        ],
    ),
]
