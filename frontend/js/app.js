
"use strict";

// ============================================
// PUNE METRO ROUTE PLANNER
// Main Application Logic
// ============================================

// ELEMENTS
const locationInput = document.getElementById("location");
const locationButton = document.getElementById("location-btn");
const locationStatus = document.getElementById("location-status");

const destinationInput = document.getElementById("destination");
const findRouteButton = document.getElementById("find-route-btn");

const loading = document.getElementById("loading");
const errorMessage = document.getElementById("error-message");
const results = document.getElementById("results");

// RESULT ELEMENTS
const nearestStation = document.getElementById("nearest-station");
const nearestDistance = document.getElementById("nearest-distance");

const destinationNearestStation =
    document.getElementById("destination-nearest-station");

const destinationStationDistance =
    document.getElementById("destination-station-distance");

const totalDistance = document.getElementById("total-distance");
const stationCount = document.getElementById("station-count");
const interchanges = document.getElementById("interchanges");
const fare = document.getElementById("fare");
const estimatedTime = document.getElementById("estimated-time");
const lines = document.getElementById("lines");
const routeList = document.getElementById("route-list");

// ============================================
// DEFAULT TEST LOCATION
// ============================================

// Used until the user obtains GPS coordinates.
if (locationInput) {
    locationInput.value = "18.5204, 73.8567";
}

// ============================================
// GPS LOCATION
// ============================================

if (locationButton) {
    locationButton.addEventListener("click", getUserLocation);
}

function getUserLocation() {
    hideError();

    if (!navigator.geolocation) {
        showError("Your browser does not support location services.");
        return;
    }

    locationButton.disabled = true;
    locationStatus.textContent = "Getting your current location...";

    navigator.geolocation.getCurrentPosition(
        function (position) {
            const latitude = position.coords.latitude;
            const longitude = position.coords.longitude;

            locationInput.value =
                `${latitude.toFixed(6)}, ${longitude.toFixed(6)}`;

            locationStatus.textContent = "✓ Current location detected";
            locationButton.disabled = false;

            if (typeof setUserLocation === "function") {
                setUserLocation(latitude, longitude);
            }
        },
        function (error) {
            locationButton.disabled = false;

            if (error.code === error.PERMISSION_DENIED) {
                locationStatus.textContent =
                    "Location permission was denied.";
                showError(
                    "Please allow location access in your browser and try again."
                );
            } else if (error.code === error.TIMEOUT) {
                locationStatus.textContent =
                    "Location request timed out.";
                showError(
                    "Your location took too long to obtain. Please try again."
                );
            } else {
                locationStatus.textContent =
                    "Unable to get your location.";
                showError(
                    "Your location could not be obtained. Check GPS and try again."
                );
            }
        },
        {
            enableHighAccuracy: true,
            timeout: 15000,
            maximumAge: 30000
        }
    );
}

// ============================================
// FIND ROUTE
// ============================================

if (findRouteButton) {
    findRouteButton.addEventListener("click", findRoute);
}

// Allow Enter to submit the destination.
if (destinationInput) {
    destinationInput.addEventListener("keydown", function (event) {
        if (event.key === "Enter") {
            event.preventDefault();
            findRoute();
        }
    });
}

async function findRoute() {
    hideError();

    // Validate the starting coordinates.
    const location = locationInput.value.trim();

    if (!location) {
        showError("Please use GPS or enter your latitude and longitude.");
        return;
    }

    const coordinates = location.split(",");

    if (coordinates.length !== 2) {
        showError(
            "Enter your location as latitude, longitude. For example: 18.5204, 73.8567"
        );
        return;
    }

    const latitude = Number(coordinates[0].trim());
    const longitude = Number(coordinates[1].trim());

    if (
        !Number.isFinite(latitude) ||
        !Number.isFinite(longitude) ||
        latitude < -90 ||
        latitude > 90 ||
        longitude < -180 ||
        longitude > 180
    ) {
        showError("Please enter valid latitude and longitude coordinates.");
        return;
    }

    // Validate destination text.
    const destination = destinationInput.value.trim();

    if (!destination) {
        showError(
            "Enter a destination, such as Phoenix Marketcity, Pune."
        );
        destinationInput.focus();
        return;
    }

    setLoading(true);

    try {
        const params = new URLSearchParams({
            lat: String(latitude),
            lon: String(longitude),
            destination: destination
        });

        const response = await fetch(`/api/route?${params.toString()}`);

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to find a metro route.");
        }

        displayRoute(data);
    } catch (error) {
        console.error("Route error:", error);

        showError(
            error.message ||
            "Something went wrong while planning your journey."
        );
    } finally {
        setLoading(false);
    }
}

// ============================================
// DISPLAY ROUTE
// ============================================

function displayRoute(data) {
    nearestStation.textContent =
        data.nearest_station || "—";

    nearestDistance.textContent =
        Number.isFinite(Number(data.distance_to_nearest_station))
            ? `${Number(data.distance_to_nearest_station).toFixed(2)} km from your location`
            : "Distance unavailable";

    if (destinationNearestStation) {
        destinationNearestStation.textContent =
            data.destination_nearest_station ||
            data.destination ||
            "—";
    }

    if (destinationStationDistance) {
        destinationStationDistance.textContent =
            data.distance_from_destination_station !== undefined
                ? `${Number(data.distance_from_destination_station).toFixed(2)} km from destination`
                : "Selected metro station";
    }

    totalDistance.textContent =
        `${Number(data.total_distance).toFixed(2)} km`;

    stationCount.textContent =
        data.station_count ?? "—";

    interchanges.textContent =
        data.interchanges ?? "—";

    fare.textContent =
        data.fare !== undefined ? `₹${data.fare}` : "—";

    estimatedTime.textContent =
        data.estimated_time !== undefined
            ? `${data.estimated_time} min`
            : "—";

    lines.textContent =
        Array.isArray(data.lines) ? data.lines.join(" → ") : "—";

    // Render the route stations safely.
    routeList.replaceChildren();

    if (Array.isArray(data.route)) {
        data.route.forEach(function (station) {
            const stationElement = document.createElement("div");
            stationElement.className = "route-station";

            const marker = document.createElement("div");
            marker.className = "station-marker";

            const name = document.createElement("div");
            name.className = "station-name";
            name.textContent = station;

            const connector = document.createElement("div");
            connector.className = "route-connector";

            stationElement.append(marker, name, connector);
            routeList.appendChild(stationElement);
        });
    }

    results.classList.remove("hidden");

    if (typeof displayRouteOnMap === "function") {
        displayRouteOnMap(data);
    }

    results.scrollIntoView({
        behavior: "smooth",
        block: "start"
    });
}

// ============================================
// LOADING
// ============================================

function setLoading(isLoading) {
    loading.classList.toggle("hidden", !isLoading);
    findRouteButton.disabled = isLoading;

    findRouteButton.textContent = isLoading
        ? "Finding Route..."
        : "Find Shortest Route";
}

// ============================================
// ERROR HANDLING
// ============================================

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove("hidden");
}

function hideError() {
    errorMessage.classList.add("hidden");
    errorMessage.textContent = "";
}
