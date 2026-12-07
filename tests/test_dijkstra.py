from backend.graph.metro_graph import MetroGraph
from backend.algorithms.dijkstra import dijkstra


metro = MetroGraph()


start = "pcmc"
destination = "ramwadi"


route, distance = dijkstra(
    metro.graph,
    start,
    destination
)


print("\n==============================")
print("       DIJKSTRA ROUTE")
print("==============================")


if route:

    print("Route:")

    for station in route:

        print(
            " ->",
            metro.stations[station]["name"]
        )

    print(
        f"\nTotal distance: {distance:.2f} km"
    )

    print(
        "Number of stations:",
        len(route)
    )

else:

    print("No route found.")


print("==============================")