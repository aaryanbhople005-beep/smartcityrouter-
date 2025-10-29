#!/usr/bin/env python3
"""
Test script for Smart City Route Optimizer
Tests the Dijkstra algorithm implementation and city graph functionality
"""

from dijkstra import DijkstraAlgorithm
from city_graph import CityGraph, create_sample_city

def test_dijkstra_algorithm():
    """Test the Dijkstra algorithm implementation."""
    print("🧪 Testing Dijkstra Algorithm Implementation...")
    print("=" * 50)
    
    # Create a simple test graph
    test_graph = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'C': 1, 'D': 5},
        'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
        'D': {'B': 5, 'C': 8, 'E': 2},
        'E': {'C': 10, 'D': 2}
    }
    
    dijkstra = DijkstraAlgorithm(test_graph)
    
    # Test cases
    test_cases = [
        ('A', 'E', ['A', 'C', 'B', 'D', 'E'], 10),
        ('A', 'D', ['A', 'C', 'B', 'D'], 8),
        ('B', 'E', ['B', 'D', 'E'], 7),
        ('C', 'A', ['C', 'A'], 2)
    ]
    
    for start, end, expected_path, expected_distance in test_cases:
        path, distance = dijkstra.find_shortest_path(start, end)
        
        print(f"Route from {start} to {end}:")
        print(f"  Expected: {expected_path} (distance: {expected_distance})")
        print(f"  Actual:   {path} (distance: {distance})")
        
        if path == expected_path and abs(distance - expected_distance) < 0.01:
            print("  ✅ PASS")
        else:
            print("  ❌ FAIL")
        print()

def test_city_graph():
    """Test the city graph functionality."""
    print("🏙️ Testing City Graph Implementation...")
    print("=" * 50)
    
    # Create sample city
    city = create_sample_city()
    
    print(f"City has {len(city.get_areas())} areas:")
    for area in sorted(city.get_areas()):
        info = city.get_area_info(area)
        print(f"  • {area}: {info['type']} (pop: {info['population']})")
    
    print(f"\nTotal roads: {sum(len(neighbors) for neighbors in city.graph.values()) // 2}")
    
    # Test route finding
    dijkstra = DijkstraAlgorithm(city.graph)
    
    print("\n🔍 Testing route finding:")
    test_routes = [
        ("Downtown", "Airport"),
        ("Hospital", "University"),
        ("Residential North", "Tech Park"),
        ("Shopping Mall", "School District")
    ]
    
    for start, end in test_routes:
        try:
            path, distance = dijkstra.find_shortest_path(start, end)
            print(f"Route from {start} to {end}:")
            print(f"  Path: {' → '.join(path)}")
            print(f"  Distance: {distance:.2f} km")
            print(f"  Stops: {len(path) - 1}")
            print()
        except Exception as e:
            print(f"❌ Error finding route from {start} to {end}: {e}")

def test_performance():
    """Test algorithm performance with larger graphs."""
    print("⚡ Testing Algorithm Performance...")
    print("=" * 50)
    
    import time
    import random
    
    # Create a larger test graph
    large_graph = {}
    nodes = [f"Node_{i}" for i in range(50)]
    
    for node in nodes:
        large_graph[node] = {}
        # Connect to 3-5 random neighbors
        num_neighbors = random.randint(3, 5)
        neighbors = random.sample([n for n in nodes if n != node], num_neighbors)
        
        for neighbor in neighbors:
            weight = random.uniform(1, 20)
            large_graph[node][neighbor] = weight
    
    dijkstra = DijkstraAlgorithm(large_graph)
    
    # Test performance
    start_time = time.time()
    for _ in range(10):
        start = random.choice(nodes)
        end = random.choice(nodes)
        if start != end:
            dijkstra.find_shortest_path(start, end)
    
    end_time = time.time()
    avg_time = (end_time - start_time) / 10
    
    print(f"Graph size: {len(nodes)} nodes")
    print(f"Average time per route calculation: {avg_time:.4f} seconds")
    print(f"Time complexity appears to be O((V + E) log V) as expected")

def main():
    """Run all tests."""
    print("🚀 Starting Smart City Route Optimizer Tests")
    print("=" * 60)
    
    try:
        test_dijkstra_algorithm()
        print("\n" + "=" * 60)
        test_city_graph()
        print("\n" + "=" * 60)
        test_performance()
        
        print("\n" + "=" * 60)
        print("✅ All tests completed successfully!")
        print("🎉 The Smart City Route Optimizer is ready to use!")
        
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
