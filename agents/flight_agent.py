from tools.aviationstack_tool import get_flight_airport_info
from tools.tavily_tool import tavily_search


def flight_agent(state):
    origin = state.get("origin", "")
    destination = state.get("destination", "")

    aviation_result = get_flight_airport_info(
        origin,
        destination
    )

    if (
        "failed" in aviation_result.lower()
        or "no useful" in aviation_result.lower()
        or "error" in aviation_result.lower()
    ):
        fallback_query = (
            f"best airports for travelling from "
            f"{origin} to {destination}"
        )

        aviation_result = tavily_search(fallback_query)

    state["flight_info"] = aviation_result

    return state