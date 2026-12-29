from agent2agent.tools.flight_tools import FAKE_FLIGHTS, book_flight, search_flights


def test_search_flights_supported_route():
    result = str(search_flights("Paris", "Rome"))
    assert "AE150" in result
    assert "MF44" in result


def test_search_flights_unknown_route():
    result = str(search_flights("Rome", "Tokyo"))
    assert "No flights found" in result
    assert "London" in result


def test_book_flight():
    result = str(book_flight("AE101", "Jane Doe"))
    assert "Booking confirmed" in result
    assert "Jane Doe" in result


def test_fake_flight_routes_are_preserved():
    assert ("london", "paris") in FAKE_FLIGHTS
