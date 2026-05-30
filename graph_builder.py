from langgraph.graph import StateGraph, START, END

from state import TripState
from agents.input_parser_agent import input_parser_agent
from agents.memory_agent import memory_agent
from agents.flight_agent import flight_agent
from agents.destination_research_agent import destination_research_agent
from agents.weather_agent import weather_agent
from agents.attraction_agent import attraction_agent
from agents.accommodation_agent import accommodation_agent
from agents.food_event_agent import food_event_agent
from agents.transport_agent import transport_agent
from agents.budget_agent import budget_agent
from agents.checklist_agent import checklist_agent
from agents.review_agent import review_agent
from agents.save_memory_agent import save_memory_agent

def build_graph():
    graph = StateGraph(TripState)

    graph.add_node("input_parser", input_parser_agent)
    graph.add_node("memory", memory_agent)
    graph.add_node("flight", flight_agent)
    graph.add_node("weather", weather_agent)
    graph.add_node("attraction", attraction_agent)
    graph.add_node("accommodation", accommodation_agent)
    graph.add_node("food_event", food_event_agent)
    graph.add_node("transport", transport_agent)
    graph.add_node("budget", budget_agent)
    graph.add_node("checklist", checklist_agent)
    graph.add_node("review", review_agent)
    graph.add_node("save_memory", save_memory_agent)
    graph.add_node(
    "destination_research",
    destination_research_agent
    )

    graph.add_edge(START, "input_parser")
    graph.add_edge("input_parser", "memory")
    graph.add_edge("memory", "destination_research")
    graph.add_edge("destination_research", "flight")
    graph.add_edge("flight", "weather")
    graph.add_edge("weather", "attraction")
    graph.add_edge("attraction", "accommodation")
    graph.add_edge("accommodation", "food_event")
    graph.add_edge("food_event", "transport")
    graph.add_edge("transport", "budget")
    graph.add_edge("budget", "checklist")
    graph.add_edge("checklist", "review")
    graph.add_edge("review", "save_memory")
    graph.add_edge("save_memory", END)
    return graph.compile()