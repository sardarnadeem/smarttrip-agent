from groq_utils import call_groq


def budget_agent(state):
    prompt = f"""
Create a realistic travel budget estimate.

Trip:
Origin: {state.get("origin")}
Destination: {state.get("destination")}
Duration: {state.get("duration_days")} days
Budget: {state.get("budget")}

Use this information:
Flight info:
{state.get("flight_info")}

Accommodation info:
{state.get("accommodation_info")}

Food and events:
{state.get("food_event_info")}

Transport:
{state.get("transport_info")}

Attractions:
{state.get("attraction_info")}

Return:
- Estimated flight cost
- Estimated accommodation cost
- Estimated food cost
- Estimated transport cost
- Estimated activities cost
- Emergency buffer
- Total estimated cost
- Whether the user is under, close to, or over budget
- Simple advice to reduce cost
"""

    result = call_groq(prompt)

    state["budget_plan"] = result

    return state