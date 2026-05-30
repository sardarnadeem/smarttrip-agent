import requests


def get_coordinates(place: str):
    url = "https://nominatim.openstreetmap.org/search"

    params = {
        "q": place,
        "format": "json",
        "limit": 1
    }

    headers = {
        "User-Agent": "SmartTripAgent/1.0"
    }

    response = requests.get(url, params=params, headers=headers, timeout=15)
    data = response.json()

    if not data:
        return None, None

    return float(data[0]["lat"]), float(data[0]["lon"])


def get_route_estimate(origin: str, destination: str) -> str:
    try:
        origin_lat, origin_lon = get_coordinates(origin)
        dest_lat, dest_lon = get_coordinates(destination)

        if not origin_lat or not dest_lat:
            return "Could not find coordinates for transport estimate."

        url = (
            f"https://router.project-osrm.org/route/v1/driving/"
            f"{origin_lon},{origin_lat};{dest_lon},{dest_lat}"
        )

        params = {
            "overview": "false"
        }

        response = requests.get(url, params=params, timeout=15)
        data = response.json()

        routes = data.get("routes", [])

        if not routes:
            return "No route found from OSRM."

        route = routes[0]

        distance_km = route["distance"] / 1000
        duration_min = route["duration"] / 60

        taxi_cost = 3.50 + (distance_km * 1.80) + (duration_min * 0.30)

        return (
            f"Estimated driving distance: {distance_km:.1f} km\n"
            f"Estimated driving duration: {duration_min:.0f} minutes\n"
            f"Estimated taxi cost: £{taxi_cost:.2f}\n"
            f"Note: This is only an approximate estimate."
        )

    except Exception as e:
        return f"OSRM transport estimate failed: {e}"