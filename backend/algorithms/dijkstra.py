import heapq


def dijkstra(graph, start, destination):
    """
    Find the shortest-distance route between
    two metro stations using Dijkstra's algorithm.

    Returns:
        route, total_distance
    """

    # Priority queue:
    # (distance, station, path)
    priority_queue = []

    heapq.heappush(
        priority_queue,
        (0, start, [start])
    )

    # Shortest known distance to each station
    shortest_distance = {
        start: 0
    }

    while priority_queue:

        current_distance, current_station, path = heapq.heappop(
            priority_queue
        )

        # Ignore outdated entries
        if current_distance > shortest_distance.get(
            current_station,
            float("inf")
        ):
            continue

        # Destination reached
        if current_station == destination:
            return path, current_distance

        # Explore neighbouring stations
        for neighbour in graph[current_station]:

            next_station = neighbour["station"]
            edge_distance = neighbour["distance"]

            new_distance = (
                current_distance + edge_distance
            )

            # Found a shorter route
            if new_distance < shortest_distance.get(
                next_station,
                float("inf")
            ):

                shortest_distance[next_station] = new_distance

                new_path = path + [next_station]

                heapq.heappush(
                    priority_queue,
                    (
                        new_distance,
                        next_station,
                        new_path
                    )
                )

    # Destination cannot be reached
    return None, float("inf")