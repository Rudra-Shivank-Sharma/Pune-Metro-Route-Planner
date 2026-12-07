
from collections import deque


def bfs(graph, start, destination):
    """
    Find a route between two metro stations using BFS.

    BFS finds the route with the minimum number
    of edges/station-to-station connections.
    """

    # Queue stores:
    # (current station, path taken so far)

    queue = deque()

    queue.append((start, [start]))

    # Keep track of visited stations
    visited = set()

    visited.add(start)

    while queue:

        current_station, path = queue.popleft()

        # Destination reached
        if current_station == destination:
            return path

        # Visit neighbouring stations
        for neighbour in graph[current_station]:

            next_station = neighbour["station"]

            if next_station not in visited:

                visited.add(next_station)

                new_path = path + [next_station]

                queue.append(
                    (next_station, new_path)
                )

    # No route found
    return None