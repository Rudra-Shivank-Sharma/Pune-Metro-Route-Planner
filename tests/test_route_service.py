from backend.services.route_service import get_route
from backend.services.fare_service import calculate_fare


start = "pcmc"
destination = "ramwadi"


result = get_route(
    start,
    destination
)


print("\n==============================")
print("         ROUTE SERVICE")
print("==============================")


if result:

    print("From:", result["start"])

    print("To:", result["destination"])

    print("\nRoute:")

    for station in result["route"]:
        print(" ->", station)

    print(
        "\nTotal distance:",
        result["total_distance"],
        "km"
    )

    print(
        "Number of stations:",
        result["station_count"]
    )

    print(
        "Lines:",
        " -> ".join(result["lines"])
    )

    print(
        "Interchanges:",
        result["interchanges"]
    )
    fare = calculate_fare(
    result["station_count"])
    print(
    "Estimated fare: ₹",
    fare
)
    print(
    "Estimated travel time:",
    result["estimated_time"],
    "minutes"
)

else:

    print("No route found.")


print("==============================")