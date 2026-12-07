# 🚇 Pune Metro Route Planner

### A Graph-Based Metro Navigation and Shortest-Path Optimization System

Pune Metro Route Planner is a web-based application developed as part of our Data Structures and Algorithms (DSA) course project. It helps users plan metro journeys across Pune by identifying nearby metro stations, calculating shortest-distance routes, and displaying journey information on an interactive map.

The project combines graph theory, geographical location processing, and web development to provide a simplified metro journey-planning experience.

---

## 🎯 Problem Statement

Passengers travelling through the Pune Metro network may find it difficult to identify the nearest metro station, determine suitable routes, and understand the interchanges required to reach their destinations.

Our project aims to simplify this process through an automated route-planning system that identifies nearby metro stations and calculates a shortest-distance metro route using graph-based algorithms.

## ✨ Key Features

- **Current Location Detection:** Identifies the user's geographical location using the browser's Geolocation API.
- **Destination Search:** Allows users to search for places such as colleges, shopping malls, landmarks, and metro stations.
- **Destination Geocoding:** Converts destination names into geographical coordinates using Nominatim.
- **Nearest Station Detection:** Identifies the nearest boarding and destination metro stations using the Haversine distance formula.
- **Shortest Route Calculation:** Uses Dijkstra's algorithm to calculate the shortest-distance route.
- **Graph Traversal:** Incorporates Breadth-First Search (BFS) for graph traversal.
- **Interchange Detection:** Identifies metro line changes along the selected route.
- **Journey Estimation:** Displays estimated metro distance, fare, travel time, station count, and interchanges.
- **Interactive Map:** Visualizes metro stations, metro lines, and the selected route using Leaflet and OpenStreetMap.

## 🛠️ Technologies Used

| Category | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, Flask |
| Graph Algorithm | Dijkstra's Algorithm |
| Graph Traversal | Breadth-First Search (BFS) |
| Distance Calculation | Haversine Formula |
| Geocoding | Nominatim |
| Map Library | Leaflet.js |
| Map Data | OpenStreetMap |
| Data Storage | JSON |

## 🧠 Data Structures and Algorithms

### 1. Graph Representation
The Pune Metro network is represented as a weighted graph:
- Vertices represent metro stations.
- Edges represent connections between adjacent stations.
- Edge weights represent distances between connected stations.
- Interchange stations connect different metro lines.

### 2. Dijkstra's Shortest-Path Algorithm
Dijkstra's algorithm is used to calculate the shortest-distance route between the nearest boarding station and the nearest destination station.

### 3. Breadth-First Search (BFS)
BFS is incorporated for graph traversal and exploration of the metro network.

### 4. Haversine Formula
The Haversine formula calculates geographical distances between two coordinate points using latitude and longitude.

## ⚙️ System Workflow

```text
        User Location
              |
              v
       Destination Input
              |
              v
       Destination Geocoding
              |
              v
     Nearest Station Detection
              |
              v
       Metro Network Graph
              |
              v
     Dijkstra's Algorithm
              |
              v
       Journey Calculation
              |
              v
       Interactive Map
              |
              v
       Route Information
```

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

## 🚀 Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

- Python 3.9 or above
- Git
- A modern web browser
- Internet connection for geocoding and map tiles

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/pune-metro-route-planner.git
```

### Step 2: Navigate to the Project Folder

```bash
cd pune-metro-route-planner
```

### Step 3: Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install flask
```

### Step 5: Run the Application

Execute the following command from the project root directory:

```bash
python -m backend.app
```

### Step 6: Open in Browser

Visit:

```text
http://127.0.0.1:5000/
```

Allow location access when prompted and enter a destination to calculate your metro route.

## 🗺️ Screenshots

Add screenshots of your working application in this section.

Suggested screenshots:

1. Main application interface.
2. Journey details and nearest metro stations.
3. Calculated metro route and station sequence.
4. Interactive Pune Metro map showing the selected route.

Example Markdown syntax:

```markdown
![Application Interface](screenshots/homepage.png)

![Route Results](screenshots/route-results.png)

![Metro Map](screenshots/metro-map.png)
```

## 🔮 Future Scope

- Real-time metro train tracking.
- Live train arrival and departure information.
- Walking distance estimation to and from metro stations.
- Multi-modal journey planning.
- Live metro service alerts.
- Mobile application development.
- Dynamic route and fare updates.

## 👥 Team Members

This project was collaboratively developed by:

- Rudra Sharma
- Prem
- Abhishek
- Shams
- Shaurya

## 🎓 Project Domain

**Data Structures and Algorithms | Web Development | Intelligent Transportation Systems**

---

*Developed as an academic engineering project to demonstrate the practical application of graph theory and shortest-path algorithms in public transportation.*

