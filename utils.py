"""
Utility functions for the Smart City Route Optimizer
"""

import json
import csv
from typing import Dict, List, Tuple
from city_graph import CityGraph

def export_city_data(city: CityGraph, filename: str):
    """
    Export city data to various formats.
    
    Args:
        city: CityGraph object
        filename: Base filename (without extension)
    """
    # Export to JSON
    json_filename = f"{filename}.json"
    city.save_to_file(json_filename)
    print(f"✅ City data exported to {json_filename}")
    
    # Export areas to CSV
    csv_filename = f"{filename}_areas.csv"
    with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Area', 'X', 'Y', 'Type', 'Population'])
        
        for area, info in city.area_info.items():
            writer.writerow([
                area, info['x'], info['y'], 
                info['type'], info['population']
            ])
    print(f"✅ Areas exported to {csv_filename}")
    
    # Export roads to CSV
    roads_filename = f"{filename}_roads.csv"
    with open(roads_filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Area1', 'Area2', 'Distance'])
        
        roads_written = set()
        for area1, neighbors in city.graph.items():
            for area2, distance in neighbors.items():
                # Avoid duplicate roads
                road_key = tuple(sorted([area1, area2]))
                if road_key not in roads_written:
                    writer.writerow([area1, area2, distance])
                    roads_written.add(road_key)
    print(f"✅ Roads exported to {roads_filename}")

def analyze_city_connectivity(city: CityGraph) -> Dict:
    """
    Analyze city connectivity and provide statistics.
    
    Args:
        city: CityGraph object
        
    Returns:
        Dictionary with connectivity statistics
    """
    stats = {
        'total_areas': len(city.get_areas()),
        'total_roads': sum(len(neighbors) for neighbors in city.graph.values()) // 2,
        'area_types': {},
        'connectivity': {},
        'isolated_areas': [],
        'highly_connected_areas': []
    }
    
    # Count area types
    for area, info in city.area_info.items():
        area_type = info['type']
        stats['area_types'][area_type] = stats['area_types'].get(area_type, 0) + 1
    
    # Analyze connectivity
    for area in city.get_areas():
        neighbors = city.get_neighbors(area)
        stats['connectivity'][area] = len(neighbors)
        
        if len(neighbors) == 0:
            stats['isolated_areas'].append(area)
        elif len(neighbors) >= 4:
            stats['highly_connected_areas'].append(area)
    
    return stats

def generate_route_report(path: List[str], distance: float, city: CityGraph) -> str:
    """
    Generate a detailed route report.
    
    Args:
        path: List of areas in the route
        distance: Total distance
        city: CityGraph object
        
    Returns:
        Formatted route report string
    """
    report = f"""
ROUTE REPORT
{'='*50}
Source: {path[0]}
Destination: {path[-1]}
Total Distance: {distance:.2f} km
Number of Areas: {len(path)}
Number of Roads: {len(path) - 1}

DETAILED PATH:
"""
    
    for i, area in enumerate(path):
        info = city.get_area_info(area)
        report += f"{i+1:2d}. {area:<20} ({info['type']}, Pop: {info['population']})\n"
        
        if i < len(path) - 1:
            next_area = path[i + 1]
            road_distance = city.graph[area][next_area]
            report += f"    └─→ {road_distance:.2f} km to {next_area}\n"
    
    report += f"""
SUMMARY:
• Route efficiency: {distance / len(path):.2f} km per area
• Area diversity: {len(set(city.get_area_info(area)['type'] for area in path))} different types
• Total population served: {sum(city.get_area_info(area)['population'] for area in path)}
"""
    
    return report

def create_custom_city() -> CityGraph:
    """
    Interactive function to create a custom city.
    This can be extended for user input.
    """
    city = CityGraph()
    
    # Example custom city
    areas = [
        ("Central Plaza", 0, 0, "commercial", 8000),
        ("North District", 0, 4, "residential", 5000),
        ("South District", 0, -4, "residential", 4500),
        ("East Industrial", 5, 0, "industrial", 2000),
        ("West Shopping", -3, 0, "commercial", 3000),
        ("University Campus", -2, 3, "educational", 6000),
        ("Medical Center", 3, 2, "healthcare", 1000),
        ("Sports Complex", 2, -2, "recreational", 500),
        ("Tech Hub", 4, -3, "commercial", 2500),
        ("Airport Terminal", 7, 1, "transport", 1500)
    ]
    
    for area_name, x, y, area_type, population in areas:
        city.add_area(area_name, x, y, area_type, population)
    
    # Add roads
    roads = [
        ("Central Plaza", "North District", 4.0, "main", 1.0),
        ("Central Plaza", "South District", 4.0, "main", 1.0),
        ("Central Plaza", "East Industrial", 5.0, "highway", 0.8),
        ("Central Plaza", "West Shopping", 3.0, "main", 1.2),
        ("North District", "University Campus", 2.5, "local", 1.1),
        ("South District", "Sports Complex", 2.8, "main", 1.0),
        ("East Industrial", "Medical Center", 2.2, "main", 1.0),
        ("East Industrial", "Airport Terminal", 2.5, "highway", 0.9),
        ("West Shopping", "University Campus", 3.2, "main", 1.1),
        ("University Campus", "Medical Center", 5.1, "main", 1.0),
        ("Sports Complex", "Tech Hub", 2.3, "main", 1.0),
        ("Tech Hub", "Airport Terminal", 3.8, "main", 1.0),
        ("Medical Center", "Airport Terminal", 2.0, "main", 1.0)
    ]
    
    for area1, area2, distance, road_type, traffic_factor in roads:
        city.add_road(area1, area2, distance, road_type, traffic_factor)
    
    return city
