from unittest.mock import patch

from agent2agent.agents.flights_agent import create_flights_agent
from agent2agent.agents.weather_agent import create_weather_agent


@patch("agent2agent.agents.weather_agent.create_model")
@patch("agent2agent.agents.weather_agent.Agent")
def test_create_weather_agent(agent_cls, create_model):
    create_weather_agent()
    agent_cls.assert_called_once()
    create_model.assert_called_once()


@patch("agent2agent.agents.flights_agent.create_model")
@patch("agent2agent.agents.flights_agent.Agent")
def test_create_flights_agent(agent_cls, create_model):
    create_flights_agent()
    agent_cls.assert_called_once()
    create_model.assert_called_once()
