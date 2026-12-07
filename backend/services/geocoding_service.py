import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


_geocode_cache = {}


def geocode_destination(place_name):
    """
    Convert a place name into latitude and longitude
    using OpenStreetMap Nominatim.

    Returns:
        {"latitude": float, "longitude": float, "name": str}
        or None if the place cannot be found.
    """

    place_name = place_name.strip()

    if not place_name:
        return None

    cache_key = place_name.casefold()

    if cache_key in _geocode_cache:
        return _geocode_cache[cache_key]

    # Bias searches towards Pune, India.
    query = place_name
    if "pune" not in query.casefold():
        query = f"{query}, Pune, Maharashtra, India"

    params = urlencode({
        "q": query,
        "format": "jsonv2",
        "limit": 1,
        "countrycodes": "in"
    })

    url = f"https://nominatim.openstreetmap.org/search?{params}"

    request = Request(
        url,
        headers={
            "User-Agent": "PuneMetroRoutePlanner/1.0 (student project)"
        }
    )

    try:
        with urlopen(request, timeout=10) as response:
            results = json.loads(response.read().decode("utf-8"))

    except (HTTPError, URLError, TimeoutError, OSError, ValueError) as exc:
        raise RuntimeError(
            "Destination search is temporarily unavailable. "
            "Please try again in a moment."
        ) from exc

    if not results:
        return None

    result = {
        "latitude": float(results[0]["lat"]),
        "longitude": float(results[0]["lon"]),
        "name": results[0].get("display_name", place_name)
    }

    _geocode_cache[cache_key] = result
    return result