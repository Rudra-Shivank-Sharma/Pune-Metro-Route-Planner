from backend.graph.metro_graph import MetroGraph
from backend.algorithms.dijkstra import dijkstra
from backend.services.time_service import calculate_travel_time


# Create the metro graph once
metro = MetroGraph()


def get_route(start, destination):
    """
    Find the shortest-distance metro route and
    return useful route information.
    """

    # -----------------------------------------
    # Run Dijkstra
    # -----------------------------------------

    route, total_distance = dijkstra(
        metro.graph,
        start,
        destination
    )

    # No route found
    if route is None:
        return None

    # -----------------------------------------
    # Get station names
    # -----------------------------------------

    station_names = []

    for station_id in route:

        station_name = metro.stations[
            station_id
        ]["name"]

        station_names.append(station_name)

    # -----------------------------------------
    # Find lines used on the route
    # -----------------------------------------

    lines = []

    for i in range(len(route) - 1):

        current_station = route[i]
        next_station = route[i + 1]

        # Find the connection between
        # current and next station
        for neighbour in metro.graph[current_station]:

            if neighbour["station"] == next_station:

                line = neighbour["line"]

                if not lines or lines[-1] != line:
                    lines.append(line)

                break

    # -----------------------------------------
    # Count interchanges
    # -----------------------------------------

    interchange_count = max(0, len(lines) - 1)

    # -----------------------------------------
    # Return complete route information
    # -----------------------------------------
    travel_time = calculate_travel_time(
    len(route),
    interchange_count
)

    return {
        "start": station_names[0],
        "destination": station_names[-1],
        "route": station_names,
        "station_ids": route,
        "total_distance": round(total_distance, 2),
        "station_count": len(route),
        "lines": lines,
        "interchanges": interchange_count,
        "estimated_time": travel_time
    }