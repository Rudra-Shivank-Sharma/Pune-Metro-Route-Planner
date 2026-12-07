// ============================================
// PUNE METRO ROUTE PLANNER
// MAP LOGIC
// ============================================


// ============================================
// CREATE LEAFLET MAP
// ============================================

const metroMap = L.map("map").setView(
    [18.5204, 73.8567],
    12
);


// ============================================
// OPEN STREET MAP
// ============================================

L.tileLayer(
    "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
    {
        attribution:
            "&copy; OpenStreetMap contributors"
    }
).addTo(metroMap);


// ============================================
// MAP LEGEND
// ============================================

const legend = L.control({
    position: "bottomright"
});

legend.onAdd = function () {

    const div = L.DomUtil.create(
        "div",
        "map-legend"
    );

    div.style.background = "white";
    div.style.padding = "12px 15px";
    div.style.borderRadius = "10px";
    div.style.boxShadow = "0 2px 8px rgba(0,0,0,0.2)";
    div.style.fontSize = "13px";
    div.style.lineHeight = "22px";

    div.innerHTML = `
        <div style="
            font-weight:700;
            font-size:14px;
            margin-bottom:6px;
        ">
            Pune Metro
        </div>

        <div>
            <span style="
                display:inline-block;
                width:28px;
                border-top:5px solid #7B2CBF;
                margin-right:8px;
                vertical-align:middle;
            "></span>
            Purple Line
        </div>

        <div>
            <span style="
                display:inline-block;
                width:28px;
                border-top:5px solid #00AEEF;
                margin-right:8px;
                vertical-align:middle;
            "></span>
            Aqua Line
        </div>

        <div>
            <span style="
                display:inline-block;
                width:28px;
                border-top:4px dashed #FF0000;
                margin-right:8px;
                vertical-align:middle;
            "></span>
            Selected Route
        </div>

        <div>
            <span style="
                display:inline-block;
                width:10px;
                height:10px;
                background:#FFFFFF;
                border:2px solid #333333;
                border-radius:50%;
                margin-left:9px;
                margin-right:9px;
                vertical-align:middle;
            "></span>
            Metro Station
        </div>
    `;

    return div;
};

legend.addTo(metroMap);


// ============================================
// GLOBAL VARIABLES
// ============================================

let stationsData = [];

let metroLayers = [];

let routeLayer = null;

let userMarker = null;

let nearestMarker = null;

let destinationMarker = null;

let routeStationMarkers = [];


// ============================================
// LOAD STATIONS
// ============================================

fetch("/api/stations")

    .then(response => {

        if (!response.ok) {

            throw new Error(
                "Unable to load station data."
            );

        }

        return response.json();

    })

    .then(stations => {

        // Make sure the API actually returned an array

        if (!Array.isArray(stations)) {

            throw new Error(
                "Station API did not return an array."
            );

        }

        stationsData = stations;

        console.log(
            "Metro stations loaded:",
            stationsData
        );

        drawMetroNetwork();

    })

    .catch(error => {

        console.error(
            "Station loading error:",
            error
        );

    });


// ============================================
// DRAW COMPLETE METRO NETWORK
// ============================================

function drawMetroNetwork() {


    // ========================================
    // PURPLE LINE
    // ========================================

    const purpleStations =
        stationsData

            .filter(station =>
                station.line.includes("Purple")
            )

            .sort(
                (a, b) =>
                    a.sequence - b.sequence
            );


    const purpleCoordinates =
        purpleStations.map(
            station => [

                station.latitude,

                station.longitude

            ]
        );


    if (purpleCoordinates.length >= 2) {

        const purpleLayer =
            L.polyline(
                purpleCoordinates,
                {
                    color: "#7B2CBF",
                    weight: 6,
                    opacity: 0.9,
                    lineCap: "round",
                    lineJoin: "round"
                }
            ).addTo(metroMap);


        metroLayers.push(
            purpleLayer
        );

    }


    // ========================================
    // AQUA LINE
    // ========================================

    const aquaStations =
        stationsData

            .filter(station =>
                station.line.includes("Aqua")
            )

            .sort(
                (a, b) =>
                    a.sequence - b.sequence
            );


    const aquaCoordinates =
        aquaStations.map(
            station => [

                station.latitude,

                station.longitude

            ]
        );


    if (aquaCoordinates.length >= 2) {

        const aquaLayer =
            L.polyline(
                aquaCoordinates,
                {
                    color: "#00AEEF",
                    weight: 6,
                    opacity: 0.9,
                    lineCap: "round",
                    lineJoin: "round"
                }
            ).addTo(metroMap);


        metroLayers.push(
            aquaLayer
        );

    }


    // ========================================
    // STATION MARKERS
    // ========================================

    stationsData.forEach(
        station => {

            const marker =
                L.circleMarker(
                    [
                        station.latitude,
                        station.longitude
                    ],
                    {
                        radius: 4,
                        color: "#333333",
                        weight: 2,
                        fillColor: "#FFFFFF",
                        fillOpacity: 1
                    }
                )
                    .addTo(metroMap);


            marker.bindPopup(`
                <b>${station.name}</b>
                <br>
                Line: ${station.line}
            `);

        }
    );


    // ========================================
    // FIT ENTIRE METRO NETWORK
    // ========================================

    const allCoordinates = [

        ...purpleCoordinates,

        ...aquaCoordinates

    ];


    if (allCoordinates.length > 0) {

        metroMap.fitBounds(
            allCoordinates,
            {
                padding: [30, 30]
            }
        );

    }

}


// ============================================
// FIND STATION
// ============================================

function findStation(
    stationName
) {

    if (!stationName) {

        return null;

    }


    return stationsData.find(
        station =>

            station.name.toLowerCase() ===
            stationName.toLowerCase()

    );

}


// ============================================
// USER LOCATION
// ============================================

function setUserLocation(
    latitude,
    longitude
) {

    console.log(
        "Setting user location:",
        latitude,
        longitude
    );


    // ----------------------------------------
    // Remove previous marker
    // ----------------------------------------

    if (userMarker) {

        metroMap.removeLayer(
            userMarker
        );

    }


    // ----------------------------------------
    // Create user marker
    // ----------------------------------------

    userMarker =
        L.marker([
            latitude,
            longitude
        ])
            .addTo(metroMap)
            .bindPopup(
                "<b>📍 Your Location</b>"
            );


    // ----------------------------------------
    // Center map
    // ----------------------------------------

    metroMap.setView(
        [
            latitude,
            longitude
        ],
        14
    );

}


// ============================================
// DISPLAY COMPLETE ROUTE
// ============================================

function displayRouteOnMap(
    data
) {

    console.log(
        "Displaying route on map:",
        data
    );


    // ========================================
    // REMOVE PREVIOUS ROUTE
    // ========================================

    clearPreviousRoute();


    // ========================================
    // USER LOCATION
    // ========================================

    if (
        data.latitude !== undefined &&
        data.longitude !== undefined
    ) {

        setUserLocation(
            data.latitude,
            data.longitude
        );

    }


    // ========================================
    // NEAREST STATION
    // ========================================

    const nearest =
        findStation(
            data.nearest_station
        );


    if (nearest) {

        nearestMarker =
            L.marker([
                nearest.latitude,
                nearest.longitude
            ])
                .addTo(metroMap)
                .bindPopup(`
                    <b>🚉 Nearest Metro Station</b>
                    <br>
                    ${nearest.name}
                    <br>
                    Distance:
                    ${Number(
                        data.distance_to_nearest_station
                    ).toFixed(2)} km
                `);

    }


    // ========================================
    // CHECK ROUTE
    // ========================================

    if (
        !Array.isArray(data.route) ||
        data.route.length < 2
    ) {

        console.error(
            "Invalid route data:",
            data
        );

        return;

    }


    // ========================================
    // BUILD ROUTE COORDINATES
    // ========================================

    const routeCoordinates = [];


    data.route.forEach(
        stationName => {

            const station =
                findStation(
                    stationName
                );


            if (station) {

                routeCoordinates.push([
                    station.latitude,
                    station.longitude
                ]);

            }

        }
    );


    // ========================================
    // DRAW SELECTED ROUTE
    // ========================================

    if (
        routeCoordinates.length >= 2
    ) {

        routeLayer =
            L.polyline(
                routeCoordinates,
                {
                    color: "#FF0000",
                    weight: 8,
                    opacity: 1,
                    dashArray: "10, 10",
                    lineCap: "round",
                    lineJoin: "round"
                }
            )
                .addTo(metroMap);


        // ====================================
        // ROUTE STATION MARKERS
        // ====================================

        data.route.forEach(
            stationName => {

                const station =
                    findStation(
                        stationName
                    );


                if (!station) {

                    return;

                }


                const marker =
                    L.circleMarker(
                        [
                            station.latitude,
                            station.longitude
                        ],
                        {
                            radius: 6,
                            color: "#FF0000",
                            weight: 2,
                            fillColor: "#FFFFFF",
                            fillOpacity: 1
                        }
                    )
                        .addTo(metroMap);


                marker.bindPopup(`
                    <b>🚇 ${station.name}</b>
                    <br>
                    Line: ${station.line}
                `);


                routeStationMarkers.push(
                    marker
                );

            }
        );


        // ====================================
        // DESTINATION MARKER
        // ====================================

        const destinationName =
            data.route[
                data.route.length - 1
            ];


        const destination =
            findStation(
                destinationName
            );


        if (destination) {

            destinationMarker =
                L.marker([
                    destination.latitude,
                    destination.longitude
                ])
                    .addTo(metroMap)
                    .bindPopup(`
                        <b>🎯 Destination</b>
                        <br>
                        ${destination.name}
                    `);

        }


        // ====================================
        // ZOOM TO SELECTED ROUTE
        // ====================================

        metroMap.fitBounds(
            routeLayer.getBounds(),
            {
                padding: [50, 50]
            }
        );

    }

}


// ============================================
// CLEAR PREVIOUS ROUTE
// ============================================

function clearPreviousRoute() {


    // ========================================
    // ROUTE LINE
    // ========================================

    if (routeLayer) {

        metroMap.removeLayer(
            routeLayer
        );

        routeLayer = null;

    }


    // ========================================
    // NEAREST STATION
    // ========================================

    if (nearestMarker) {

        metroMap.removeLayer(
            nearestMarker
        );

        nearestMarker = null;

    }


    // ========================================
    // DESTINATION
    // ========================================

    if (destinationMarker) {

        metroMap.removeLayer(
            destinationMarker
        );

        destinationMarker = null;

    }


    // ========================================
    // ROUTE STATION MARKERS
    // ========================================

    routeStationMarkers.forEach(
        marker => {

            metroMap.removeLayer(
                marker
            );

        }
    );


    routeStationMarkers = [];

}