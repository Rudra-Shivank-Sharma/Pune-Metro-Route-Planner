def calculate_fare(station_count):
    """
    Calculate estimated metro fare based on
    the number of stations travelled.

    This is a project-level fare model.
    """

    if station_count <= 1:
        return 10

    elif station_count <= 3:
        return 10

    elif station_count <= 6:
        return 20

    elif station_count <= 9:
        return 30

    elif station_count <= 12:
        return 40

    else:
        return 50