from backend.graph.metro_graph import MetroGraph
from backend.algorithms.bfs import bfs


# Create metro graph
metro = MetroGraph()


# Test route
start = "pcmc"
destination = "ramwadi"


route = bfs(
    metro.graph,
    start,
    destination
)


print("\n==============================")
print("          BFS ROUTE")
print("==============================")


if route:

    print("Route:")

    for station in route:

        print(
            " ->",
            metro.stations[station]["name"]
        )

    print("\nNumber of stations:", len(route))

else:

    print("No route found.")


print("==============================")