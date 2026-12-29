from agent2agent.tools.weather_tools import FAKE_WEATHER, get_weather


def test_get_weather_supported_city():
    result = str(get_weather("Rome"))
    assert "Rome" in result
    assert FAKE_WEATHER["rome"] in result


def test_get_weather_unknown_city():
    result = str(get_weather("Atlantis"))
    assert "No weather data available" in result
    assert "london" in result
