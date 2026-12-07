import json
import os

from backend.algorithms.distance import haversine_distance


def load_stations():
    """
    Load all metro stations from stations.json.
    """

    current_file = os.path.abspath(__file__)

    backend_folder = os.path.dirname(
        os.path.dirname(current_file)
    )

    stations_file = os.path.join(
        backend_folder,
        "data",
        "stations.json"
    )

    with open(stations_file, "r", encoding="utf-8") as file:
        stations = json.load(file)

    return stations


def find_nearest_station(user_lat, user_lon):
    """
    Find the nearest Pune Metro station
    to the user's location.

    Returns:
        Nearest station and distance.
    """

    stations = load_stations()

    nearest_station = None
    minimum_distance = float("inf")

    for station in stations:

        distance = haversine_distance(
            user_lat,
            user_lon,
            station["latitude"],
            station["longitude"]
        )

        if distance < minimum_distance:

            minimum_distance = distance
            nearest_station = station

    return nearest_station, minimum_distance