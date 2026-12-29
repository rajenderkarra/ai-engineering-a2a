from agent2agent.skills.flight_skills import FLIGHTS_SKILLS
from agent2agent.skills.weather_skills import WEATHER_SKILLS


def test_weather_skill():
    assert [skill.id for skill in WEATHER_SKILLS] == ["get_weather"]


def test_flight_skills():
    assert [skill.id for skill in FLIGHTS_SKILLS] == ["search_flights", "book_flight"]
