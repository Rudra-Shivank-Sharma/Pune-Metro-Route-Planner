from backend.services.route_service import get_route
from backend.services.fare_service import calculate_fare
from backend.services.time_service import calculate_travel_time
from backend.algorithms.nearest_station import find_nearest_station


def plan_journey(
    user_lat,
    user_lon,
    destination,
    destination_lat=None,
    destination_lon=None,
    destination_name=None
):
    """
    Plan a metro journey.

    If destination coordinates are supplied, find the
    nearest metro station to the destination first.
    Otherwise, treat destination as an existing station ID.
    """

    # 1. Find the nearest station to the user's location.
    nearest_station, distance_to_station = find_nearest_station(
        user_lat,
        user_lon
    )

    if nearest_station is None:
        return None

    start_station_id = nearest_station["id"]

    # 2. Resolve the destination station.
    destination_nearest_station = None
    distance_to_destination_station = 0.0

    if destination_lat is not None and destination_lon is not None:
        (
            destination_nearest_station,
            distance_to_destination_station
        ) = find_nearest_station(
            destination_lat,
            destination_lon
        )

        if destination_nearest_station is None:
            return None

        destination_station_id = destination_nearest_station["id"]

    else:
        # Backward compatibility with station-ID searches.
        destination_station_id = destination

    # 3. Find the shortest metro route.
    route_result = get_route(
        start_station_id,
        destination_station_id
    )

    if route_result is None:
        return None

    # 4. Calculate fare and estimated metro travel time.
    fare = calculate_fare(route_result["station_count"])

    travel_time = calculate_travel_time(
        route_result["station_count"],
        route_result["interchanges"]
    )

    # 5. Return existing fields plus destination details.
    result = {
        "nearest_station": nearest_station["name"],
        "nearest_station_id": start_station_id,
        "distance_to_nearest_station": round(
            distance_to_station, 2
        ),
        "destination": route_result["destination"],
        "route": route_result["route"],
        "station_ids": route_result["station_ids"],
        "total_distance": route_result["total_distance"],
        "station_count": route_result["station_count"],
        "lines": route_result["lines"],
        "interchanges": route_result["interchanges"],
        "fare": fare,
        "estimated_time": travel_time,
        "destination_place": destination_name
    }

    if destination_nearest_station is not None:
        result.update({
            "destination_nearest_station":
                destination_nearest_station["name"],
            "destination_station_id":
                destination_nearest_station["id"],
            "distance_from_destination_station": round(
                distance_to_destination_station, 2
            ),
            "destination_latitude": destination_lat,
            "destination_longitude": destination_lon
        })

    return result