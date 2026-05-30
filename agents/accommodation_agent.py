from tools.tavily_tool import tavily_search


def accommodation_agent(state):
    destination = state.get("destination", "")
    budget = state.get("budget", "")
    preferences = state.get("preferences", {}).get("raw_preferences", "")

    query = (
        f"best budget areas to stay in {destination}, "
        f"cheap hotels or hostels in {destination}, "
        f"safe affordable neighbourhoods, "
        f"budget {budget}, preferences {preferences}"
    )

    result = tavily_search(query)

    state["accommodation_info"] = result

    return state