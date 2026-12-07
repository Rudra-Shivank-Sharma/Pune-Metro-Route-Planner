from backend.algorithms.nearest_station import find_nearest_station


# Example user location
user_lat = 18.5204
user_lon = 73.8567


nearest_station, distance = find_nearest_station(
    user_lat,
    user_lon
)


print("\n==============================")
print("   NEAREST PUNE METRO STATION")
print("==============================")

print(f"Station  : {nearest_station['name']}")
print(f"Line     : {nearest_station['line']}")
print(f"Distance : {distance:.2f} km")
print("==============================")