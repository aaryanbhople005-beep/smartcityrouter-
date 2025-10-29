import heapq
from typing import Dict, List, Tuple, Optional

class DijkstraAlgorithm:
    """
    Implementation of Dijkstra's Algorithm for finding shortest paths
    in a weighted graph representing a city map.
    """
    
    def __init__(self, graph: Dict[str, Dict[str, float]]):
        """
        Initialize the Dijkstra algorithm with a graph.
        
        Args:
            graph: Dictionary representing the graph where keys are nodes
                   and values are dictionaries of neighbors with weights
        """
        self.graph = graph
    
    def find_shortest_path(self, start: str, end: str) -> Tuple[List[str], float]:
        """
        Find the shortest path from start to end using Dijkstra's algorithm.
        
        Args:
            start: Starting node
            end: Destination node
            
        Returns:
            Tuple of (path as list of nodes, total distance)
        """
        if start not in self.graph or end not in self.graph:
            raise ValueError("Start or end node not found in graph")
        
        # Priority queue: (distance, current_node, path)
        pq = [(0, start, [start])]
        visited = set()
        distances = {node: float('inf') for node in self.graph}
        distances[start] = 0
        
        while pq:
            current_dist, current_node, current_path = heapq.heappop(pq)
            
            if current_node in visited:
                continue
                
            visited.add(current_node)
            
            # If we reached the destination
            if current_node == end:
                return current_path, current_dist
            
            # Explore neighbors
            for neighbor, weight in self.graph[current_node].items():
                if neighbor not in visited:
                    new_dist = current_dist + weight
                    
                    if new_dist < distances[neighbor]:
                        distances[neighbor] = new_dist
                        new_path = current_path + [neighbor]
                        heapq.heappush(pq, (new_dist, neighbor, new_path))
        
        # No path found
        return [], float('inf')
    
    def find_all_shortest_paths(self, start: str) -> Dict[str, Tuple[List[str], float]]:
        """
        Find shortest paths from start to all other nodes.
        
        Args:
            start: Starting node
            
        Returns:
            Dictionary mapping each node to (path, distance)
        """
        if start not in self.graph:
            raise ValueError("Start node not found in graph")
        
        # Priority queue: (distance, current_node, path)
        pq = [(0, start, [start])]
        visited = set()
        distances = {node: float('inf') for node in self.graph}
        distances[start] = 0
        paths = {start: ([start], 0)}
        
        while pq:
            current_dist, current_node, current_path = heapq.heappop(pq)
            
            if current_node in visited:
                continue
                
            visited.add(current_node)
            paths[current_node] = (current_path, current_dist)
            
            # Explore neighbors
            for neighbor, weight in self.graph[current_node].items():
                if neighbor not in visited:
                    new_dist = current_dist + weight
                    
                    if new_dist < distances[neighbor]:
                        distances[neighbor] = new_dist
                        new_path = current_path + [neighbor]
                        heapq.heappush(pq, (new_dist, neighbor, new_path))
        
        return paths
