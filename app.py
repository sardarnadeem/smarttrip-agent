import streamlit as st
from graph_builder import build_graph


st.set_page_config(
    page_title="SmartTrip Agent",
    page_icon="✈️",
    layout="wide"
)

st.title("SmartTrip Agent: Multi-Agent AI Travel Planner")
st.write("Plan a trip using AI agents, flight data, web search, and memory.")

with st.form("trip_form"):
    destination = st.text_input("Where do you want to travel?", "Paris")
    origin = st.text_input("Where are you travelling from?", "London")
    duration_days = st.number_input("How many days is your trip?", min_value=1, max_value=30, value=3)
    budget = st.text_input("What is your approximate budget?", "£500")
    travel_date = st.text_input("When do you want to travel?", "15 July 2026")
    interests = st.text_input("What are your interests?", "food, museums, sightseeing")
    preferences = st.text_input("Any preferences?", "halal food, budget hotels, public transport")

    submitted = st.form_submit_button("Generate Smart Trip Plan")

if submitted:
    user_input = f"""
    I want to travel to {destination} from {origin}.
    Duration: {duration_days} days.
    Budget: {budget}.
    Travel date: {travel_date}.
    Interests: {interests}.
    Preferences: {preferences}.
    """

    initial_state = {
        "user_input": user_input,
        "origin": origin,
        "destination": destination,
        "duration_days": duration_days,
        "travel_date": travel_date,
        "budget": budget,
        "interests": [item.strip() for item in interests.split(",")],
        "preferences": {
            "raw_preferences": preferences
        },
        "memory": {},
        "destination_research": "",
        "flight_info": "",
        "accommodation_info": "",
        "weather_info": "",
        "attraction_info": "",
        "food_event_info": "",
        "transport_info": "",
        "budget_plan": "",
        "checklist": "",
        "final_plan": ""
    }

    progress_box = st.empty()

    steps = [
        "Input Parser Agent",
        "Memory Agent",
        "Destination Research Agent",
        "Flight Agent",
        "Weather Agent",
        "Attraction Agent",
        "Accommodation Agent",
        "Food and Event Agent",
        "Transport Agent",
        "Budget Agent",
        "Checklist Agent",
        "Review Agent",
        "Save Memory Agent"
    ]

    progress_text = "### Agent Progress\n\n"

    for step in steps:
        progress_text += f"⏳ {step}\n\n"

    progress_box.markdown(progress_text)

    with st.spinner("Running SmartTrip agents..."):
        graph = build_graph()
        result = graph.invoke(initial_state)

    completed_text = "### Agent Progress\n\n"

    for step in steps:
        completed_text += f"✅ {step}\n\n"

    progress_box.markdown(completed_text)

    st.success("Trip planning completed.")

    st.subheader("Parsed Trip Brief")

    parsed_trip = result.get("parsed_trip", "")

    if parsed_trip:
        st.text(parsed_trip)
    else:
        st.error("Parsed Trip Brief is empty. The Input Parser Agent did not return text.")
        st.json(result)

    st.subheader("Memory Used")
    st.json(result.get("memory", {}))

    st.subheader("Flight and Airport Information")
    st.write(result.get("flight_info", ""))

    st.subheader("Weather Forecast")
    st.write(result.get("weather_info", ""))

    st.subheader("Attractions")
    st.write(result.get("attraction_info", ""))

    st.subheader("Accommodation Advice")
    st.write(result.get("accommodation_info", ""))

    st.subheader("Food and Events")
    st.write(result.get("food_event_info", ""))

    st.subheader("Transport Estimate")
    st.write(result.get("transport_info", ""))

    st.subheader("Budget Plan")
    st.write(result.get("budget_plan", ""))

    st.subheader("Travel Checklist")
    st.write(result.get("checklist", ""))

    st.subheader("Destination Research")

    st.write(
        result.get(
            "destination_research",
            ""
        )
    )
    st.subheader("Final Smart Trip Plan")
    st.write(result.get("final_plan", ""))
    final_plan = result.get("final_plan", "")

    st.download_button(
        label="Download Travel Plan",
        data=final_plan,
        file_name="smarttrip_plan.txt",
        mime="text/plain"
    )