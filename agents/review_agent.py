from groq_utils import call_groq


def short_text(text, limit=1200):
    if not text:
        return ""
    text = str(text)
    return text[:limit]


def review_agent(state):
    prompt = f"""
Create the final SmartTrip travel plan.

Trip:
Origin: {state.get("origin")}
Destination: {state.get("destination")}
Duration: {state.get("duration_days")} days
Travel date: {state.get("travel_date")}
Budget: {state.get("budget")}
Interests: {state.get("interests")}
Preferences: {state.get("preferences")}
Memory: {state.get("memory")}

Use this summarised agent information:

Destination research:
{short_text(state.get("destination_research"), 700)}

Flight information:
{short_text(state.get("flight_info"), 700)}

Accommodation:
{short_text(state.get("accommodation_info"), 700)}

Weather:
{short_text(state.get("weather_info"), 500)}

Attractions:
{short_text(state.get("attraction_info"), 700)}

Food and events:
{short_text(state.get("food_event_info"), 700)}

Transport:
{short_text(state.get("transport_info"), 700)}

Budget plan:
{short_text(state.get("budget_plan"), 700)}

Checklist:
{short_text(state.get("checklist"), 700)}

Return with these sections:
1. Trip Summary
2. Best Travel Option
3. Accommodation Advice
4. Weather Advice
5. Day-by-Day Itinerary
6. Food and Events
7. Transport Plan
8. Budget Breakdown
9. Packing Checklist
10. Final Tips
"""

    result = call_groq(prompt)

    state["final_plan"] = result

    return state