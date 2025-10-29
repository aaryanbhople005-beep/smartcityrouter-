# 🏙️ Smart City Route Optimizer

A comprehensive GUI-based application that uses **Dijkstra's Algorithm** to find the shortest route between locations in a smart city. This project demonstrates the practical application of graph algorithms in solving real-world transportation problems.

## 🎯 Project Overview

The Smart City Route Optimizer simulates a mini version of modern navigation systems used in smart cities. It represents city areas as nodes (vertices) and roads connecting them as edges with distances or travel times as weights.

### Key Features

- **Interactive GUI** for selecting source and destination areas
- **Dijkstra's Algorithm** implementation for optimal shortest path finding
- **Visual city map** with route highlighting using NetworkX and Matplotlib
- **Real-time route calculation** and detailed information display
- **Support for weighted edges** (distance/time with traffic factors)
- **City statistics** and area information
- **Comprehensive testing** and demonstration scripts

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Required packages (see requirements.txt)

### Installation

1. **Clone or download** the project files
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python main.py
   ```

## 📁 Project Structure

```
smartcityrouting/
├── main.py              # Main application entry point
├── gui.py               # GUI interface implementation
├── dijkstra.py          # Dijkstra's Algorithm implementation
├── city_graph.py        # City graph data structure
├── utils.py             # Utility functions
├── test_system.py       # System testing script
├── demo.py              # Demonstration script
├── requirements.txt     # Python dependencies
└── README.md           # Project documentation
```

## 🔧 How It Works

### 1. City Representation
- **Nodes (Vertices)**: City areas (Downtown, Residential North, Hospital, etc.)
- **Edges**: Roads connecting areas with weighted distances
- **Weights**: Distance in kilometers with traffic congestion factors

### 2. Algorithm Implementation
- **Dijkstra's Algorithm**: Greedy algorithm for shortest path finding
- **Time Complexity**: O((V + E) log V)
- **Space Complexity**: O(V)
- **Guarantees**: Optimal shortest path solution

### 3. User Interface
- **Source/Destination Selection**: Dropdown menus for area selection
- **Route Calculation**: Real-time shortest path computation
- **Visualization**: Interactive city map with route highlighting
- **Detailed Reports**: Comprehensive route information

## 🌍 Real-World Applications

### Emergency Services
- **Ambulance routing** to accident sites
- **Fire truck dispatch** to emergency locations
- **Police response** optimization

### Public Transportation
- **Bus route planning** and optimization
- **Metro system** connectivity
- **Multi-modal transportation** integration

### Logistics & Delivery
- **Package delivery** route optimization
- **Supply chain** management
- **Fleet management** systems

### Smart City Infrastructure
- **Traffic management** and congestion control
- **Dynamic routing** based on real-time conditions
- **Environmental impact** reduction through optimized routes

## 🧪 Testing & Demonstration

### Run Tests
```bash
python test_system.py
```

### View Demonstration
```bash
python demo.py
```

### Test Coverage
- ✅ Dijkstra algorithm correctness
- ✅ City graph functionality
- ✅ Route finding accuracy
- ✅ Performance analysis
- ✅ Error handling

## 📊 Sample City Data

The application includes a pre-built sample city with:

- **10 Areas**: Downtown, Residential North/South, Industrial East, Shopping Mall, Hospital, School District, Airport, Tech Park, University
- **18 Roads**: Various road types (highway, main, local) with traffic factors
- **Different Area Types**: Commercial, Residential, Educational, Industrial, Healthcare, Transport
- **Population Data**: Realistic population numbers for each area

## 🔬 Algorithm Analysis

### Dijkstra's Algorithm Characteristics

**Advantages:**
- ✅ Guarantees optimal solution
- ✅ Efficient for single-source shortest path
- ✅ Works well with non-negative weights
- ✅ Suitable for real-time applications

**Time Complexity:**
- **Best Case**: O((V + E) log V)
- **Average Case**: O((V + E) log V)
- **Worst Case**: O((V + E) log V)

**Space Complexity:**
- **Memory**: O(V) for distance array and priority queue

## 🎨 GUI Features

### Main Interface
- **Clean, modern design** with intuitive controls
- **Real-time visualization** of city map and routes
- **Comprehensive route information** display
- **City statistics** and area details

### Visualization Components
- **NetworkX graph** representation
- **Matplotlib integration** for plotting
- **Route highlighting** with different colors
- **Interactive map** with area labels and distances

## 🛠️ Technical Implementation

### Core Components

1. **DijkstraAlgorithm Class**
   - Priority queue implementation using heapq
   - Efficient shortest path calculation
   - Support for weighted graphs

2. **CityGraph Class**
   - Graph data structure for city representation
   - Area and road management
   - JSON import/export functionality

3. **SmartCityRouteOptimizer GUI**
   - Tkinter-based interface
   - Matplotlib integration for visualization
   - Real-time route calculation and display

## 📈 Performance Metrics

- **Small cities** (< 50 areas): < 0.01 seconds per route
- **Medium cities** (50-200 areas): < 0.1 seconds per route
- **Large cities** (200+ areas): < 1 second per route

## 🔮 Future Enhancements

- **Real-time traffic data** integration
- **Multiple algorithm support** (A*, Bellman-Ford)
- **3D visualization** capabilities
- **Mobile app** development
- **API integration** with mapping services
- **Machine learning** for traffic prediction

## 👥 Group Information

**Course**: Design and Analysis of Algorithms (DAA)  
**Project**: Smart City Route Optimizer  
**Algorithm**: Dijkstra's Algorithm  
**Application**: Transportation and Logistics Optimization  

## 📝 Usage Examples

### Basic Route Finding
1. Launch the application: `python main.py`
2. Select source area from dropdown
3. Select destination area from dropdown
4. Click "Find Optimal Route"
5. View route on map and detailed information

### Programmatic Usage
```python
from dijkstra import DijkstraAlgorithm
from city_graph import create_sample_city

# Create city and algorithm
city = create_sample_city()
dijkstra = DijkstraAlgorithm(city.graph)

# Find shortest path
path, distance = dijkstra.find_shortest_path("Downtown", "Airport")
print(f"Route: {' → '.join(path)}")
print(f"Distance: {distance:.2f} km")
```

## 🎓 Educational Value

This project demonstrates:
- **Graph theory** concepts and applications
- **Algorithm design** and implementation
- **Data structures** (graphs, priority queues)
- **GUI development** with Python
- **Real-world problem solving**
- **Software engineering** best practices

---

**Ready to optimize your city's routes? Run `python main.py` and start exploring!** 🚀
