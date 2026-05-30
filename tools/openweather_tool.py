import os
import requests
from dotenv import load_dotenv

load_dotenv()


def get_weather_forecast(destination: str) -> str:
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        return "OpenWeather API key is missing. Add OPENWEATHER_API_KEY to your .env file."

    try:
        geo_url = "http://api.openweathermap.org/geo/1.0/direct"

        geo_params = {
            "q": destination,
            "limit": 1,
            "appid": api_key
        }

        geo_response = requests.get(geo_url, params=geo_params, timeout=15)
        geo_data = geo_response.json()

        if not geo_data:
            return "No weather location found."

        lat = geo_data[0]["lat"]
        lon = geo_data[0]["lon"]

        weather_url = "https://api.openweathermap.org/data/2.5/forecast"

        weather_params = {
            "lat": lat,
            "lon": lon,
            "appid": api_key,
            "units": "metric"
        }

        weather_response = requests.get(weather_url, params=weather_params, timeout=15)
        weather_data = weather_response.json()

        if "list" not in weather_data:
            return f"Weather data unavailable: {weather_data}"

        forecasts = weather_data["list"][:8]

        output = []

        for item in forecasts:
            date_time = item.get("dt_txt", "Unknown time")
            temp = item.get("main", {}).get("temp", "N/A")
            condition = item.get("weather", [{}])[0].get("description", "N/A")

            output.append(
                f"{date_time}: {temp}°C, {condition}"
            )

        return "\n".join(output)

    except Exception as e:
        return f"OpenWeather forecast failed: {e}"