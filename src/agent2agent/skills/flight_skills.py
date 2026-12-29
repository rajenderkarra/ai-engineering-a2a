from a2a.types import AgentSkill

FLIGHTS_SKILLS = [
    AgentSkill(
        id="search_flights",
        name="Search Flights",
        description=(
            "Searches for available flights between two cities. "
            "Returns airline, flight number, departure/arrival times, and price."
        ),
        tags=["flights", "search", "travel", "airlines", "booking"],
        examples=[
            "Find flights from New York to London",
            "Search for flights from Paris to Rome",
            "What flights go from Dubai to Bangkok?",
        ],
    ),
    AgentSkill(
        id="book_flight",
        name="Book Flight",
        description="Books a specific flight for a passenger.",
        tags=["booking", "reservation", "flights", "travel"],
        examples=[
            "Book flight AE303 for John Smith",
            "Reserve flight TA501 for Jane Doe",
        ],
    ),
]
