import os
import requests
from dotenv import load_dotenv

load_dotenv()


BASE_URL = "http://api.aviationstack.com/v1"


def search_airports(keyword: str) -> str:
    api_key = os.getenv("AVIATIONSTACK_API_KEY")

    if not api_key:
        return "AviationStack API key is missing. Add AVIATIONSTACK_API_KEY to your .env file."

    try:
        url = f"{BASE_URL}/airports"

        params = {
            "access_key": api_key,
            "search": keyword,
            "limit": 5
        }

        response = requests.get(url, params=params, timeout=15)
        data = response.json()

        if "error" in data:
            return f"AviationStack error: {data['error']}"

        airports = data.get("data", [])

        if not airports:
            return "No useful airport information found from AviationStack."

        output = []

        for airport in airports:
            name = airport.get("airport_name", "Unknown airport")
            iata = airport.get("iata_code", "N/A")
            city = airport.get("city_iata_code", "N/A")
            country = airport.get("country_name", "N/A")
            timezone = airport.get("timezone", "N/A")

            output.append(
                f"Airport: {name}\n"
                f"IATA Code: {iata}\n"
                f"City Code: {city}\n"
                f"Country: {country}\n"
                f"Timezone: {timezone}"
            )

        return "\n\n".join(output)

    except Exception as e:
        return f"AviationStack airport search failed: {e}"


def get_flight_airport_info(origin: str, destination: str) -> str:
    origin_info = search_airports(origin)
    destination_info = search_airports(destination)

    return (
        "Origin airport information:\n"
        f"{origin_info}\n\n"
        "Destination airport information:\n"
        f"{destination_info}"
    )