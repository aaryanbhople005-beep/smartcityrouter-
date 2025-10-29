#!/usr/bin/env python3
"""
Demonstration script for Smart City Route Optimizer
Shows example usage and key features
"""

from dijkstra import DijkstraAlgorithm
from city_graph import CityGraph, create_sample_city
from utils import analyze_city_connectivity, generate_route_report

def demonstrate_algorithm():
    """Demonstrate the Dijkstra algorithm with examples."""
    print("🎯 DIJKSTRA'S ALGORITHM DEMONSTRATION")
    print("=" * 60)
    
    # Create sample city
    city = create_sample_city()
    dijkstra = DijkstraAlgorithm(city.graph)
    
    print("🏙️ Sample Smart City Areas:")
    for area in sorted(city.get_areas()):
        info = city.get_area_info(area)
        print(f"  • {area}: {info['type']} (Population: {info['population']})")
    
    print(f"\n📊 City Statistics:")
    stats = analyze_city_connectivity(city)
    print(f"  • Total Areas: {stats['total_areas']}")
    print(f"  • Total Roads: {stats['total_roads']}")
    print(f"  • Area Types: {len(stats['area_types'])}")
    print(f"  • Highly Connected Areas: {len(stats['highly_connected_areas'])}")
    
    print(f"\n🔗 Highly Connected Areas:")
    for area in stats['highly_connected_areas']:
        connections = stats['connectivity'][area]
        print(f"  • {area}: {connections} connections")
    
    print("\n" + "=" * 60)
    print("🚗 ROUTE FINDING EXAMPLES")
    print("=" * 60)
    
    # Example routes
    example_routes = [
        ("Downtown", "Airport", "Emergency route for medical transport"),
        ("Hospital", "University", "Student medical services"),
        ("Residential North", "Tech Park", "Commuter route"),
        ("Shopping Mall", "School District", "Parent pickup route"),
        ("University", "Airport", "Student travel route")
    ]
    
    for start, end, description in example_routes:
        print(f"\n📍 {description}")
        print(f"   From: {start} → To: {end}")
        
        try:
            path, distance = dijkstra.find_shortest_path(start, end)
            
            if path:
                print(f"   ✅ Route found!")
                print(f"   🛣️  Path: {' → '.join(path)}")
                print(f"   📏 Distance: {distance:.2f} km")
                print(f"   🚦 Stops: {len(path) - 1}")
                
                # Show detailed report
                report = generate_route_report(path, distance, city)
                print("   📋 Detailed Report:")
                for line in report.split('\n'):
                    if line.strip():
                        print(f"      {line}")
            else:
                print(f"   ❌ No route found")
                
        except Exception as e:
            print(f"   ❌ Error: {e}")

def demonstrate_algorithm_complexity():
    """Demonstrate algorithm complexity analysis."""
    print("\n" + "=" * 60)
    print("⚡ ALGORITHM COMPLEXITY ANALYSIS")
    print("=" * 60)
    
    print("""
📚 Dijkstra's Algorithm Analysis:

🔹 Time Complexity: O((V + E) log V)
   • V = number of vertices (areas)
   • E = number of edges (roads)
   • Uses priority queue (heap) for efficient minimum extraction

🔹 Space Complexity: O(V)
   • Distance array: O(V)
   • Priority queue: O(V)
   • Visited set: O(V)

🔹 Key Characteristics:
   • Greedy algorithm - makes locally optimal choices
   • Guarantees shortest path (optimal solution)
   • Works with non-negative edge weights
   • Single-source shortest path algorithm

🔹 Real-world Performance:
   • Excellent for city-scale routing (hundreds of areas)
   • Used in GPS navigation systems
   • Suitable for real-time applications
   • Handles dynamic traffic conditions well
    """)

def demonstrate_applications():
    """Demonstrate real-world applications."""
    print("\n" + "=" * 60)
    print("🌍 REAL-WORLD APPLICATIONS")
    print("=" * 60)
    
    applications = [
        {
            "title": "🚑 Emergency Services",
            "description": "Ambulances and fire trucks need fastest routes",
            "example": "Hospital → Accident Site",
            "benefit": "Saves lives by reducing response time"
        },
        {
            "title": "🚌 Public Transportation",
            "description": "Bus and metro route optimization",
            "example": "Bus Station → University",
            "benefit": "Improves efficiency and reduces travel time"
        },
        {
            "title": "📦 Delivery Services",
            "description": "Package delivery route planning",
            "example": "Warehouse → Multiple Delivery Points",
            "benefit": "Reduces fuel costs and delivery time"
        },
        {
            "title": "🚗 Traffic Management",
            "description": "Dynamic traffic routing and congestion control",
            "example": "Real-time route suggestions",
            "benefit": "Reduces traffic congestion and pollution"
        },
        {
            "title": "🏭 Logistics Optimization",
            "description": "Supply chain and distribution networks",
            "example": "Factory → Distribution Centers",
            "benefit": "Optimizes resource utilization"
        }
    ]
    
    for app in applications:
        print(f"\n{app['title']}")
        print(f"   Description: {app['description']}")
        print(f"   Example: {app['example']}")
        print(f"   Benefit: {app['benefit']}")

def main():
    """Run the demonstration."""
    print("🎉 SMART CITY ROUTE OPTIMIZER DEMONSTRATION")
    print("=" * 60)
    print("This demonstration shows the capabilities of our")
    print("Dijkstra's Algorithm-based route optimization system.")
    print("=" * 60)
    
    try:
        demonstrate_algorithm()
        demonstrate_algorithm_complexity()
        demonstrate_applications()
        
        print("\n" + "=" * 60)
        print("🎯 CONCLUSION")
        print("=" * 60)
        print("""
✅ The Smart City Route Optimizer successfully demonstrates:

🔹 Efficient shortest path finding using Dijkstra's Algorithm
🔹 Real-world applicability to transportation problems
🔹 Scalable solution for city-scale routing
🔹 User-friendly GUI interface for practical use
🔹 Comprehensive visualization and reporting

🚀 Ready for deployment in smart city infrastructure!
        """)
        
    except Exception as e:
        print(f"❌ Demonstration failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
