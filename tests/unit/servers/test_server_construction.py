from unittest.mock import patch

from agent2agent.servers.flights_server import create_flights_server
from agent2agent.servers.weather_server import create_weather_server


@patch("agent2agent.servers.weather_server.A2AServer")
@patch("agent2agent.servers.weather_server.create_weather_agent")
def test_create_weather_server(create_agent, server_cls, test_settings):
    create_weather_server()
    create_agent.assert_called_once()
    server_cls.assert_called_once()


@patch("agent2agent.servers.flights_server.A2AServer")
@patch("agent2agent.servers.flights_server.create_flights_agent")
def test_create_flights_server(create_agent, server_cls, test_settings):
    create_flights_server()
    create_agent.assert_called_once()
    server_cls.assert_called_once()
