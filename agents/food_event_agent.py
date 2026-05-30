from tools.tavily_tool import tavily_search


def food_event_agent(state):
    destination = state.get("destination", "")
    travel_date = state.get("travel_date", "")
    interests = ", ".join(state.get("interests", []))
    preferences = state.get("preferences", {}).get("raw_preferences", "")

    query = (
        f"best cheap food, halal restaurants, food markets, "
        f"and events in {destination} around {travel_date}. "
        f"User interests: {interests}. Preferences: {preferences}."
    )

    result = tavily_search(query)

    state["food_event_info"] = result

    return state