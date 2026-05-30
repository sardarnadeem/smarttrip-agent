from typing import Any, Dict, List
from typing_extensions import TypedDict


class TripState(TypedDict):
    user_input: str

    origin: str
    destination: str
    duration_days: int
    travel_date: str
    budget: str
    interests: List[str]
    preferences: Dict[str, Any]

    memory: Dict[str, Any]

    destination_research: str
    flight_info: str
    accommodation_info: str
    weather_info: str
    attraction_info: str
    food_event_info: str
    transport_info: str
    budget_plan: str
    checklist: str
    final_plan: str