from memory_store import update_memory_from_state


def save_memory_agent(state):
    update_memory_from_state(state)
    return state