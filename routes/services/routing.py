import requests
from django.conf import settings


def geocode_location(location):
    url = "https://api.openrouteservice.org/geocode/search"

    params = {
        "api_key": settings.ORS_API_KEY,
        "text": location,
        "boundary.country": "USA",
        "size": 1,
    }

    response = requests.get(url, params=params, timeout=20)
    response.raise_for_status()

    data = response.json()

    if not data["features"]:
        raise ValueError(f"Location not found: {location}")

    return data["features"][0]["geometry"]["coordinates"]


def get_route(start, finish):
    start_coords = geocode_location(start)
    finish_coords = geocode_location(finish)

    url = "https://api.openrouteservice.org/v2/directions/driving-car/geojson"

    headers = {
        "Authorization": settings.ORS_API_KEY,
        "Content-Type": "application/json",
    }

    body = {
        "coordinates": [start_coords, finish_coords],
        "units": "mi",
    }

    response = requests.post(url, json=body, headers=headers, timeout=30)
    response.raise_for_status()

    data = response.json()
    route = data["features"][0]

    return {
        "distance_miles": route["properties"]["summary"]["distance"],
        "geometry": route["geometry"],
    }