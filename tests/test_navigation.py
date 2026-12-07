from backend.services.navigation_service import plan_journey


# -----------------------------------------
# Test user location
# -----------------------------------------

user_lat = 18.5204
user_lon = 73.8567


# -----------------------------------------
# Destination
# -----------------------------------------

destination = "ramwadi"


# -----------------------------------------
# Plan journey
# -----------------------------------------

result = plan_journey(
    user_lat,
    user_lon,
    destination
)


print("\n==============================")
print("       COMPLETE JOURNEY")
print("==============================")


if result:

    print(
        "Nearest Station:",
        result["nearest_station"]
    )

    print(
        "Distance to Station:",
        result["distance_to_nearest_station"],
        "km"
    )

    print(
        "Destination:",
        result["destination"]
    )

    print("\nRoute:")

    for station in result["route"]:

        print(" ->", station)

    print(
        "\nTotal Metro Distance:",
        result["total_distance"],
        "km"
    )

    print(
        "Number of Stations:",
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

    print(
        "Estimated Fare: ₹",
        result["fare"]
    )

    print(
        "Estimated Time:",
        result["estimated_time"],
        "minutes"
    )

else:

    print("No route found.")


print("==============================")