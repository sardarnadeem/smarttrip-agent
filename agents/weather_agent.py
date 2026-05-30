from tools.openweather_tool import get_weather_forecast


def weather_agent(state):
    destination = state.get("destination", "")

    result = get_weather_forecast(destination)

    state["weather_info"] = result

    return state