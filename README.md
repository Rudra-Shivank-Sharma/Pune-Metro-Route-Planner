# 🚇 Pune Metro Route Planner

**A Smart, Graph-Based Shortest Route Planning System for Pune Metro**

## 📌 About the Project

Pune Metro Route Planner is a web-based application developed as part of our Data Structures and Algorithms course project. It helps users find convenient metro routes across Pune by identifying the nearest metro stations and calculating the shortest-distance path to their destination.

The application combines graph algorithms, geographical distance calculations, location detection, and interactive map visualization to simplify metro journey planning.

## 🎯 Problem Statement

Finding an efficient metro route can be challenging for passengers who are unfamiliar with the metro network. Identifying the nearest station, selecting the appropriate route, and understanding line interchanges can make journey planning difficult.

Our project addresses this problem by providing an automated route-planning system that calculates the shortest metro route between a user's current location and a selected destination.

## ✨ Features

- **Current Location Detection:** Detects the user's location using browser geolocation.
- **Destination Search:** Search for metro stations, colleges, malls, and landmarks in Pune.
- **Geocoding:** Converts destination names into geographical coordinates.
- **Nearest Station Detection:** Finds the nearest metro station to the user's location and destination.
- **Shortest Path Calculation:** Calculates routes using Dijkstra's shortest-path algorithm.
- **Metro Interchange Detection:** Identifies changes between metro lines.
- **Journey Details:** Displays metro distance, estimated fare, travel time, and number of stations.
- **Interactive Map:** Displays metro lines, stations, and selected routes on a map.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Backend web framework and API |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Frontend functionality |
| Dijkstra's Algorithm | Shortest-path calculation |
| Breadth-First Search (BFS) | Graph traversal |
| Haversine Formula | Geographical distance calculation |
| Leaflet.js | Interactive map visualization |
| OpenStreetMap | Map data and tiles |
| Nominatim | Destination geocoding |
| JSON | Metro station data storage |

## 🧠 Data Structures and Algorithms

### 1. Graph Representation
The Pune Metro network is represented as a weighted graph.

- Vertices represent metro stations.
- Edges represent connections between stations.
- Edge weights represent distances between connected stations.
- Interchange stations connect different metro lines.

### 2. Dijkstra's Algorithm
Dijkstra's algorithm calculates the shortest-distance path between the selected starting and destination metro stations.

### 3. Breadth-First Search (BFS)
BFS is used for traversing and exploring the metro network graph.

### 4. Haversine Formula
The Haversine formula calculates the geographical distance between two locations using latitude and longitude coordinates.

## ⚙️ How the System Works

1. The user allows access to their current geographical location.
2. The user enters a destination.
3. The destination is converted into geographical coordinates through geocoding.
4. The application identifies the nearest metro stations to both locations.
5. The Pune Metro network is represented as a weighted graph.
6. Dijkstra's algorithm calculates the shortest-distance metro route.
7. The application calculates and displays journey information.
8. The selected route is visualized on the interactive map.

## 🏗️ Project Structure

```text
Pune-Metro-Route-Planner/
│
├── backend/
│   ├── algorithms/
│   │   ├── nearest_station.py
│   │   ├── distance.py
│   │   ├── dijkstra.py
│   │   └── bfs.py
│   │
│   ├── data/
│   │   └── stations.json
│   │
│   ├── graph/
│   │   └── metro_graph.py
│   │
│   ├── services/
│   │   ├── navigation_service.py
│   │   ├── route_service.py
│   │   ├── fare_service.py
│   │   ├── time_service.py
│   │   └── geocoding_service.py
│   │
│   └── app.py
│
├── frontend/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   ├── app.js
│   │   ├── map.js
│   │   └── route.js
│   │
│   └── index.html
│
├── README.md
└── .gitignore
```

## 🚀 Installation and Execution

### Prerequisites

- Python 3.9 or above
- Git
- Modern web browser
- Internet connection

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/pune-metro-route-planner.git
```

### Step 2: Open the Project Directory

```bash
cd pune-metro-route-planner
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Flask

```bash
pip install flask
```

### Step 6: Run the Application

Execute this command from the main project directory:

```bash
python -m backend.app
```

### Step 7: Open the Application

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

Allow location access, enter your destination, and click **Find Shortest Route**.

## 🔮 Future Scope

- Real-time metro train tracking.
- Live train arrival and departure information.
- Walking distance estimation to metro stations.
- Integration of additional public transportation options.
- Live service alerts and metro updates.
- Mobile application development.
- Improved route optimization and journey recommendations.

## 👥 Team Members

This project was developed collaboratively by:

- Rudra Sharma
- Prem
- Abhishek
- Shams
- Shaurya

## 🎓 Project Domain

Data Structures and Algorithms | Web Development | Graph Theory | Intelligent Transportation Systems

---

**Developed as an academic engineering project to demonstrate the practical application of data structures, graph algorithms, and web technologies in urban transportation.**
