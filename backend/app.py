
from flask import Flask, request, jsonify, send_from_directory
import os

from backend.services.navigation_service import plan_journey
from backend.services.geocoding_service import geocode_destination
from backend.algorithms.nearest_station import load_stations


# ============================================
# PATHS
# ============================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")


# ============================================
# FLASK APP
# ============================================

app = Flask(
    __name__,
    static_folder=FRONTEND_DIR,
    static_url_path=""
)


# ============================================
# FRONTEND
# ============================================

@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


# ============================================
# ROUTE API
# ============================================

@app.route("/api/route", methods=["GET"])
def get_route():
    try:
        latitude = float(request.args.get("lat"))
        longitude = float(request.args.get("lon"))
        destination = (request.args.get("destination") or "").strip()

        if not (-90 <= latitude <= 90):
            return jsonify({"error": "Invalid latitude"}), 400

        if not (-180 <= longitude <= 180):
            return jsonify({"error": "Invalid longitude"}), 400

        if not destination:
            return jsonify({"error": "Destination is required"}), 400

        stations = load_stations()
        station_ids = {station["id"] for station in stations}

        # Existing metro station ID
        if destination in station_ids:
            result = plan_journey(
                latitude,
                longitude,
                destination
            )

        # Real-world place name
        else:
            place = geocode_destination(destination)

            if place is None:
                return jsonify({
                    "error": (
                        "Destination not found. Try a more specific "
                        "name, such as Phoenix Marketcity, Pune."
                    )
                }), 404

            result = plan_journey(
                latitude,
                longitude,
                destination=None,
                destination_lat=place["latitude"],
                destination_lon=place["longitude"],
                destination_name=place["name"]
            )

        if result is None:
            return jsonify({"error": "No metro route found"}), 404

        return jsonify(result)

    except (TypeError, ValueError):
        return jsonify({
            "error": "Please provide valid latitude and longitude."
        }), 400

    except RuntimeError as error:
        return jsonify({"error": str(error)}), 503

    except Exception:
        app.logger.exception("Failed to calculate metro route")
        return jsonify({
            "error": "An unexpected error occurred while planning the journey."
        }), 500


# ============================================
# STATIONS API
# ============================================

@app.route("/api/stations", methods=["GET"])
def get_stations():
    try:
        stations = load_stations()
        return jsonify(stations)

    except Exception:
        app.logger.exception("Failed to load station data")
        return jsonify({
            "error": "Unable to load metro station data."
        }), 500


# ============================================
# START SERVER
# ============================================

if __name__ == "__main__":
    app.run(debug=True)
