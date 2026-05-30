from tools.tavily_tool import tavily_search


def destination_research_agent(state):
    destination = state.get("destination", "")

    query = f"""
    Best things to do in {destination},
    best tourist areas,
    budget travel tips,
    safety advice,
    public transport tips
    """

    result = tavily_search(query)

    state["destination_research"] = result

    return state