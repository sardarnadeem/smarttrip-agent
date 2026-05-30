import json
from pathlib import Path


MEMORY_PATH = Path("memory/user_memory.json")


DEFAULT_MEMORY = {
    "food_preference": "",
    "travel_style": "",
    "preferred_transport": "",
    "interests": [],
    "avoid": [],
    "previous_destinations": []
}


def load_memory() -> dict:
    if not MEMORY_PATH.exists():
        save_memory(DEFAULT_MEMORY)
        return DEFAULT_MEMORY

    try:
        with open(MEMORY_PATH, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        save_memory(DEFAULT_MEMORY)
        return DEFAULT_MEMORY


def save_memory(memory: dict) -> None:
    MEMORY_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(MEMORY_PATH, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=2)


def update_memory_from_state(state: dict) -> None:
    memory = load_memory()

    destination = state.get("destination", "")
    preferences = state.get("preferences", {})
    interests = state.get("interests", [])

    if destination:
        previous = memory.get("previous_destinations", [])
        if destination not in previous:
            previous.append(destination)
        memory["previous_destinations"] = previous

    if interests:
        old_interests = memory.get("interests", [])
        memory["interests"] = list(set(old_interests + interests))

    if preferences.get("food_preference"):
        memory["food_preference"] = preferences["food_preference"]

    if preferences.get("travel_style"):
        memory["travel_style"] = preferences["travel_style"]

    if preferences.get("preferred_transport"):
        memory["preferred_transport"] = preferences["preferred_transport"]

    if preferences.get("avoid"):
        old_avoid = memory.get("avoid", [])
        new_avoid = preferences["avoid"]

        if isinstance(new_avoid, str):
            new_avoid = [new_avoid]

        memory["avoid"] = list(set(old_avoid + new_avoid))

    save_memory(memory)