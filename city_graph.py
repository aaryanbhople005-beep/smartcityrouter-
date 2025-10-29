from typing import Dict, List, Tuple
import json

class CityGraph:
    """
    Represents a city as a weighted graph where nodes are areas
    and edges are roads with distances/travel times.
    """
    
    def __init__(self):
        """Initialize an empty city graph."""
        self.graph: Dict[str, Dict[str, float]] = {}
        self.area_info: Dict[str, Dict] = {}  # Additional info about areas
    
    def add_area(self, area_name: str, x: float = 0, y: float = 0, 
                 area_type: str = "residential", population: int = 0):
        """
        Add an area (node) to the city graph.
        
        Args:
            area_name: Name of the area
            x, y: Coordinates for visualization
            area_type: Type of area (residential, commercial, industrial, etc.)
            population: Population of the area
        """
        if area_name not in self.graph:
            self.graph[area_name] = {}
            self.area_info[area_name] = {
                'x': x, 'y': y, 'type': area_type, 'population': population
            }
    
    def add_road(self, area1: str, area2: str, distance: float, 
                 road_type: str = "normal", traffic_factor: float = 1.0):
        """
        Add a road (edge) between two areas.
        
        Args:
            area1, area2: Names of the areas to connect
            distance: Distance in kilometers
            road_type: Type of road (highway, main, local)
            traffic_factor: Traffic congestion factor (1.0 = normal)
        """
        if area1 not in self.graph:
            self.add_area(area1)
        if area2 not in self.graph:
            self.add_area(area2)
        
        # Weighted distance considering traffic
        weighted_distance = distance * traffic_factor
        
        self.graph[area1][area2] = weighted_distance
        self.graph[area2][area1] = weighted_distance
    
    def get_areas(self) -> List[str]:
        """Get list of all areas in the city."""
        return list(self.graph.keys())
    
    def get_neighbors(self, area: str) -> Dict[str, float]:
        """Get neighbors of an area with their distances."""
        return self.graph.get(area, {})
    
    def get_area_info(self, area: str) -> Dict:
        """Get additional information about an area."""
        return self.area_info.get(area, {})
    
    def save_to_file(self, filename: str):
        """Save the city graph to a JSON file."""
        data = {
            'graph': self.graph,
            'area_info': self.area_info
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_from_file(self, filename: str):
        """Load the city graph from a JSON file."""
        with open(filename, 'r') as f:
            data = json.load(f)
        self.graph = data['graph']
        self.area_info = data['area_info']

def create_sample_city() -> CityGraph:
    """
    Create a sample city with various areas and roads.
    This represents a small smart city with different types of areas.
    """
    city = CityGraph()
    
    # Add areas with coordinates and types
    areas = [
        ("Downtown", 0, 0, "commercial", 5000),
        ("Residential North", 0, 3, "residential", 3000),
        ("Residential South", 0, -3, "residential", 2500),
        ("Industrial East", 4, 0, "industrial", 1000),
        ("Shopping Mall", -2, 1, "commercial", 2000),
        ("Hospital", 2, 2, "healthcare", 500),
        ("School District", -1, -2, "educational", 1500),
        ("Airport", 6, 1, "transport", 800),
        ("Tech Park", 3, -2, "commercial", 1200),
        ("University", -3, 0, "educational", 4000)
    ]
    
    for area_name, x, y, area_type, population in areas:
        city.add_area(area_name, x, y, area_type, population)
    
    # Add roads with distances and traffic factors
    roads = [
        # Main roads (highways)
        ("Downtown", "Residential North", 3.2, "highway", 0.8),
        ("Downtown", "Residential South", 3.1, "highway", 0.8),
        ("Downtown", "Industrial East", 4.0, "highway", 0.7),
        ("Downtown", "Shopping Mall", 2.5, "main", 1.2),
        
        # Secondary roads
        ("Residential North", "Hospital", 2.8, "main", 1.0),
        ("Residential South", "School District", 1.5, "local", 1.1),
        ("Industrial East", "Airport", 2.5, "highway", 0.9),
        ("Shopping Mall", "University", 1.8, "main", 1.3),
        
        # Cross connections
        ("Hospital", "Airport", 4.2, "main", 1.0),
        ("School District", "Tech Park", 4.5, "main", 1.1),
        ("University", "Residential South", 2.2, "local", 1.2),
        ("Tech Park", "Industrial East", 1.8, "main", 1.0),
        
        # Additional connections for better connectivity
        ("Downtown", "Hospital", 2.2, "main", 1.1),
        ("Downtown", "School District", 2.8, "main", 1.0),
        ("Residential North", "Shopping Mall", 3.5, "main", 1.2),
        ("Residential South", "Tech Park", 3.8, "main", 1.0),
        ("Hospital", "Tech Park", 2.1, "main", 1.0),
        ("School District", "University", 2.0, "local", 1.1)
    ]
    
    for area1, area2, distance, road_type, traffic_factor in roads:
        city.add_road(area1, area2, distance, road_type, traffic_factor)
    
    return city
