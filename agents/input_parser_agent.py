from groq_utils import call_groq


def input_parser_agent(state):
    user_input = state.get("user_input", "")

    prompt = f"""
Extract the travel information from this request.

User request:
{user_input}

Return the answer in this exact format:

Origin:
Destination:
Duration:
Travel Date:
Budget:
Interests:
Food Preference:
Preferred Transport:
Travel Style:
Avoid:
"""

    result = call_groq(prompt)

    state["parsed_trip"] = result

    preferences = {}

    for line in result.split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)

            key = key.strip().lower()
            value = value.strip()

            if key == "food preference":
                preferences["food_preference"] = value

            elif key == "preferred transport":
                preferences["preferred_transport"] = value

            elif key == "travel style":
                preferences["travel_style"] = value

            elif key == "avoid":
                preferences["avoid"] = value

    state["preferences"].update(preferences)

    return state