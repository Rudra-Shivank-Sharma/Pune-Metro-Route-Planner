import json
import os

from backend.algorithms.distance import haversine_distance


class MetroGraph:

    def __init__(self):
        self.graph = {}
        self.stations = {}

        self.load_stations()
        self.load_connections()

    # -----------------------------------------
    # Load station information
    # -----------------------------------------
    def load_stations(self):

        current_file = os.path.abspath(__file__)

        backend_folder = os.path.dirname(
            os.path.dirname(current_file)
        )

        stations_file = os.path.join(
            backend_folder,
            "data",
            "stations.json"
        )

        with open(stations_file, "r", encoding="utf-8") as file:
            stations = json.load(file)

        for station in stations:

            station_id = station["id"]

            self.stations[station_id] = station

            # Create empty adjacency list
            self.graph[station_id] = []

    # -----------------------------------------
    # Load connections and calculate weights
    # -----------------------------------------
    def load_connections(self):

        current_file = os.path.abspath(__file__)

        backend_folder = os.path.dirname(
            os.path.dirname(current_file)
        )

        connections_file = os.path.join(
            backend_folder,
            "data",
            "connections.json"
        )

        with open(connections_file, "r", encoding="utf-8") as file:
            connections = json.load(file)

        for connection in connections:

            source = connection["from"]
            destination = connection["to"]
            line = connection["line"]

            # Get coordinates of both stations
            source_station = self.stations[source]
            destination_station = self.stations[destination]

            # Calculate geographical distance
            distance = haversine_distance(
                source_station["latitude"],
                source_station["longitude"],
                destination_station["latitude"],
                destination_station["longitude"]
            )

            # Source -> Destination
            self.graph[source].append({
                "station": destination,
                "line": line,
                "distance": distance
            })

            # Destination -> Source
            self.graph[destination].append({
                "station": source,
                "line": line,
                "distance": distance
            })

    # -----------------------------------------
    # Display graph
    # -----------------------------------------
    def display_graph(self):

        for station, neighbours in self.graph.items():

            station_name = self.stations[station]["name"]

            print(f"\n{station_name}:")

            for neighbour in neighbours:

                neighbour_name = self.stations[
                    neighbour["station"]
                ]["name"]

                print(
                    f"    -> {neighbour_name}"
                    f" ({neighbour['line']})"
                    f" [{neighbour['distance']:.2f} km]"
                )