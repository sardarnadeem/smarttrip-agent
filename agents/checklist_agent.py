from groq_utils import call_groq


def checklist_agent(state):
    prompt = f"""
Create a practical travel checklist for this trip.

Destination: {state.get("destination")}
Duration: {state.get("duration_days")} days
Travel date: {state.get("travel_date")}
Preferences: {state.get("preferences")}
Weather:
{state.get("weather_info")}

Include:
- Documents
- Clothing
- Weather-based items
- Money/payment
- Phone/technology
- Food/diet reminders
- Transport reminders
"""

    result = call_groq(prompt)

    state["checklist"] = result

    return state