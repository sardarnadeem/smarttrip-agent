from tools.osrm_tool import get_route_estimate
from tools.tavily_tool import tavily_search


def transport_agent(state):
    origin = state.get("origin", "")
    destination = state.get("destination", "")

    route_info = get_route_estimate(origin, destination)

    public_transport_query = (
        f"public transport fares and travel pass prices in {destination} 2026"
    )

    public_transport_info = tavily_search(public_transport_query, max_results=3)

    result = (
        "Taxi / car estimate:\n"
        f"{route_info}\n\n"
        "Public transport information:\n"
        f"{public_transport_info}"
    )

    state["transport_info"] = result

    return state