import time

from strands import tool

from agent2agent.core.exceptions import ToolExecutionError
from agent2agent.core.logging import get_logger, log_event

logger = get_logger(__name__)

# --- Fake Flight Data ----------------------------------------------------
# In a real app this would query a flights API or database.
# Here we use a dictionary keyed by (origin, destination) tuples.
FAKE_FLIGHTS = {
    ("london", "paris"): [
        {
            "airline": "AirEurope",
            "flight": "AE101",
            "depart": "08:00",
            "arrive": "10:30",
            "price": "$120",
        },
        {
            "airline": "SkyWings",
            "flight": "SW202",
            "depart": "14:00",
            "arrive": "16:30",
            "price": "$95",
        },
    ],
    ("new york", "london"): [
        {
            "airline": "TransAtlantic",
            "flight": "TA501",
            "depart": "22:00",
            "arrive": "10:00+1",
            "price": "$450",
        },
        {
            "airline": "AirEurope",
            "flight": "AE303",
            "depart": "18:00",
            "arrive": "06:00+1",
            "price": "$380",
        },
    ],
    ("tokyo", "sydney"): [
        {
            "airline": "PacificAir",
            "flight": "PA701",
            "depart": "09:00",
            "arrive": "20:00",
            "price": "$520",
        },
    ],
    ("paris", "rome"): [
        {
            "airline": "AirEurope",
            "flight": "AE150",
            "depart": "07:30",
            "arrive": "09:30",
            "price": "$85",
        },
        {
            "airline": "MedFly",
            "flight": "MF44",
            "depart": "12:00",
            "arrive": "14:00",
            "price": "$70",
        },
    ],
    ("dubai", "bangkok"): [
        {
            "airline": "GulfAir",
            "flight": "GA880",
            "depart": "02:00",
            "arrive": "12:00",
            "price": "$340",
        },
    ],
    ("new york", "cancun"): [
        {
            "airline": "SunJet",
            "flight": "SJ610",
            "depart": "06:00",
            "arrive": "10:00",
            "price": "$250",
        },
        {
            "airline": "SkyWings",
            "flight": "SW415",
            "depart": "11:00",
            "arrive": "15:00",
            "price": "$210",
        },
    ],
}


@tool
def search_flights(origin: str, destination: str) -> str:
    """Search for available flights between two cities.

    Args:
        origin: Departure city name.
        destination: Arrival city name.

    Returns:
        A formatted list of available flights or a message if none found.
    """
    started = time.perf_counter()
    log_event(
        logger,
        "Flight search request",
        event="tool_request",
        tool_name="search_flights",
        arguments={"origin": origin, "destination": destination},
    )
    try:
        # Normalize both cities to lowercase for dictionary lookup
        key = (origin.strip().lower(), destination.strip().lower())
        flights = FAKE_FLIGHTS.get(key)
        if not flights:
            available = [f"{o.title()} -> {d.title()}" for o, d in FAKE_FLIGHTS.keys()]
            response = (
                f"No flights found from {origin} to {destination}. "
                f"Available routes: {', '.join(available)}"
            )
        else:
            lines = [f"Flights from {origin.title()} to {destination.title()}:"]
            for flight in flights:
                lines.append(
                    f"  {flight['airline']} {flight['flight']}: depart {flight['depart']}, "
                    f"arrive {flight['arrive']}, price {flight['price']}"
                )
            response = "\n".join(lines)
        log_event(
            logger,
            "Flight search response",
            event="tool_response",
            tool_name="search_flights",
            duration_ms=round((time.perf_counter() - started) * 1000, 3),
            success=True,
            result=response,
        )
        return response
    except Exception as exc:
        raise ToolExecutionError("Failed to execute search_flights") from exc


@tool
def book_flight(flight_number: str, passenger_name: str) -> str:
    """Book a specific flight for a passenger.

    Args:
        flight_number: The flight number to book (e.g. AE101).
        passenger_name: Name of the passenger.

    Returns:
        Booking confirmation or error message.
    """
    started = time.perf_counter()
    log_event(
        logger,
        "Flight booking request",
        event="tool_request",
        tool_name="book_flight",
        arguments={"flight_number": flight_number, "passenger_name": "[REDACTED]"},
    )
    try:
        for flights in FAKE_FLIGHTS.values():
            for flight in flights:
                if flight["flight"].upper() == flight_number.strip().upper():
                    # The confirmation number is deterministic for this demo.
                    response = (
                        f"Booking confirmed! {passenger_name} is booked on "
                        f"{flight['airline']} flight {flight['flight']} "
                        f"(depart {flight['depart']}, arrive {flight['arrive']}). "
                        f"Total: {flight['price']}. "
                        f"Confirmation #: TRV-{hash(flight_number + passenger_name) % 100000:05d}"
                    )
                    log_event(
                        logger,
                        "Flight booking response",
                        event="tool_response",
                        tool_name="book_flight",
                        duration_ms=round((time.perf_counter() - started) * 1000, 3),
                        success=True,
                    )
                    return response
        response = f"Flight {flight_number} not found. Please search for available flights first."
        log_event(
            logger,
            "Flight booking response",
            event="tool_response",
            tool_name="book_flight",
            duration_ms=round((time.perf_counter() - started) * 1000, 3),
            success=False,
        )
        return response
    except Exception as exc:
        raise ToolExecutionError("Failed to execute book_flight") from exc
