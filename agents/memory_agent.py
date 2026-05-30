from memory_store import load_memory


def memory_agent(state):
    memory = load_memory()

    state["memory"] = memory

    prefs = state.get("preferences", {})

    if not prefs.get("food_preference"):
        prefs["food_preference"] = memory.get("food_preference", "")

    if not prefs.get("travel_style"):
        prefs["travel_style"] = memory.get("travel_style", "")

    if not prefs.get("preferred_transport"):
        prefs["preferred_transport"] = memory.get(
            "preferred_transport",
            ""
        )

    state["preferences"] = prefs

    return state