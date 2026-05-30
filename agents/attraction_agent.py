from tools.opentripmap_tool import get_attractions


def attraction_agent(state):
    destination = state.get("destination", "")

    result = get_attractions(destination)

    state["attraction_info"] = result

    return state