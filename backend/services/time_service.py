def calculate_travel_time(station_count, interchange_count):
    """
    Estimate metro travel time.

    Assumptions:
    - Average time between stations: 2.5 minutes
    - Time required for each interchange: 5 minutes
    """

    if station_count <= 1:
        return 0

    # Number of station-to-station journeys
    segments = station_count - 1

    # Average metro travel time
    travel_time = segments * 2.5

    # Additional interchange time
    interchange_time = interchange_count * 5

    total_time = travel_time + interchange_time

    return round(total_time)