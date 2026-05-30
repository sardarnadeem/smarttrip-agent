import os
import requests
from dotenv import load_dotenv

load_dotenv()


def get_attractions(destination: str) -> str:
    api_key = os.getenv("OPENTRIPMAP_API_KEY")

    if not api_key:
        return "OpenTripMap API key is missing. Add OPENTRIPMAP_API_KEY to your .env file."

    try:
        geo_url = "https://api.opentripmap.com/0.1/en/places/geoname"
        geo_params = {
            "name": destination,
            "apikey": api_key
        }

        geo_response = requests.get(geo_url, params=geo_params, timeout=15)
        geo_data = geo_response.json()

        lat = geo_data.get("lat")
        lon = geo_data.get("lon")

        if not lat or not lon:
            return "Could not find destination coordinates for attractions."

        places_url = "https://api.opentripmap.com/0.1/en/places/radius"
        places_params = {
            "radius": 5000,
            "lon": lon,
            "lat": lat,
            "limit": 10,
            "format": "json",
            "apikey": api_key
        }

        places_response = requests.get(places_url, params=places_params, timeout=15)
        places = places_response.json()

        if not places:
            return "No attractions found from OpenTripMap."

        output = []

        for place in places:
            name = place.get("name", "Unnamed place")
            kinds = place.get("kinds", "N/A")
            distance = round(place.get("dist", 0), 1)

            if name and name != "Unnamed place":
                output.append(
                    f"Attraction: {name}\n"
                    f"Type: {kinds}\n"
                    f"Distance from centre: {distance}m"
                )

        if not output:
            return "No named attractions found from OpenTripMap."

        return "\n\n".join(output)

    except Exception as e:
        return f"OpenTripMap attraction search failed: {e}"