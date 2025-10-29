import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import networkx as nx
from typing import List, Tuple
import threading

from dijkstra import DijkstraAlgorithm
from city_graph import CityGraph, create_sample_city

class SmartCityRouteOptimizer:
    """
    GUI application for Smart City Route Optimizer using Dijkstra's Algorithm.
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("Smart City Route Optimizer")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize city and algorithm
        self.city = create_sample_city()
        self.dijkstra = DijkstraAlgorithm(self.city.graph)
        
        # Variables
        self.source_var = tk.StringVar()
        self.destination_var = tk.StringVar()
        self.route_result = None
        self.show_weights_var = tk.BooleanVar(value=False)
        
        self.setup_ui()
        self.update_area_lists()
    
    def setup_ui(self):
        """Set up the user interface."""
        # Main title
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        title_frame.pack(fill='x', padx=10, pady=5)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(title_frame, text="🏙️ Smart City Route Optimizer", 
                              font=('Arial', 20, 'bold'), fg='white', bg='#2c3e50')
        title_label.pack(expand=True)
        
        subtitle_label = tk.Label(title_frame, text="Using Dijkstra's Algorithm", 
                                font=('Arial', 12), fg='#ecf0f1', bg='#2c3e50')
        subtitle_label.pack()
        
        # Main content frame
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Left panel - Controls
        left_panel = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        left_panel.pack(side='left', fill='y', padx=(0, 5))
        left_panel.configure(width=350)
        left_panel.pack_propagate(False)
        
        # Right panel - Visualization
        right_panel = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        right_panel.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        self.setup_controls(left_panel)
        self.setup_visualization(right_panel)
    
    def setup_controls(self, parent):
        """Set up the control panel."""
        # Control title
        control_title = tk.Label(parent, text="Route Planning", 
                               font=('Arial', 16, 'bold'), bg='white')
        control_title.pack(pady=10)
        
        # Source selection
        source_frame = tk.Frame(parent, bg='white')
        source_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(source_frame, text="Source Area:", 
                font=('Arial', 12, 'bold'), bg='white').pack(anchor='w')
        
        self.source_combo = ttk.Combobox(source_frame, textvariable=self.source_var,
                                       font=('Arial', 11), state='readonly')
        self.source_combo.pack(fill='x', pady=5)
        
        # Destination selection
        dest_frame = tk.Frame(parent, bg='white')
        dest_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(dest_frame, text="Destination Area:", 
                font=('Arial', 12, 'bold'), bg='white').pack(anchor='w')
        
        self.dest_combo = ttk.Combobox(dest_frame, textvariable=self.destination_var,
                                     font=('Arial', 11), state='readonly')
        self.dest_combo.pack(fill='x', pady=5)
        
        # Find route button
        find_button = tk.Button(parent, text="Find Optimal Route", 
                               font=('Arial', 12, 'bold'), bg='#3498db', 
                               fg='white', relief='raised', bd=3,
                               command=self.find_route)
        find_button.pack(pady=20, padx=20, fill='x')

        # Toggle edge labels
        toggle_frame = tk.Frame(parent, bg='white')
        toggle_frame.pack(fill='x', padx=20)
        tk.Checkbutton(toggle_frame, text="Show edge weights on map", 
                       variable=self.show_weights_var, bg='white',
                       command=lambda: self.draw_city_map(
                           self.route_result[0] if self.route_result else None
                       )).pack(anchor='w')
        
        # Route information
        info_frame = tk.LabelFrame(parent, text="Route Information", 
                                 font=('Arial', 12, 'bold'), bg='white')
        info_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.route_text = scrolledtext.ScrolledText(info_frame, height=15, 
                                                   font=('Courier', 10), 
                                                   wrap=tk.WORD, state='disabled')
        self.route_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        # City statistics
        stats_frame = tk.LabelFrame(parent, text="City Statistics", 
                                  font=('Arial', 12, 'bold'), bg='white')
        stats_frame.pack(fill='x', padx=20, pady=10)
        
        stats_text = f"""
Total Areas: {len(self.city.get_areas())}
Total Roads: {sum(len(neighbors) for neighbors in self.city.graph.values()) // 2}

Area Types:
• Commercial: {len([a for a in self.city.area_info.values() if a['type'] == 'commercial'])}
• Residential: {len([a for a in self.city.area_info.values() if a['type'] == 'residential'])}
• Educational: {len([a for a in self.city.area_info.values() if a['type'] == 'educational'])}
• Industrial: {len([a for a in self.city.area_info.values() if a['type'] == 'industrial'])}
• Healthcare: {len([a for a in self.city.area_info.values() if a['type'] == 'healthcare'])}
• Transport: {len([a for a in self.city.area_info.values() if a['type'] == 'transport'])}
        """
        
        stats_label = tk.Label(stats_frame, text=stats_text, 
                              font=('Arial', 10), bg='white', justify='left')
        stats_label.pack(padx=10, pady=10)
    
    def setup_visualization(self, parent):
        """Set up the visualization panel."""
        # Visualization title
        viz_title = tk.Label(parent, text="City Map & Route Visualization", 
                           font=('Arial', 16, 'bold'), bg='white')
        viz_title.pack(pady=10)
        
        # Create matplotlib figure
        self.fig = Figure(figsize=(10, 8), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, parent)
        self.canvas.get_tk_widget().pack(fill='both', expand=True, padx=10, pady=10)
        
        # Initial city visualization
        self.draw_city_map()
    
    def update_area_lists(self):
        """Update the area lists in combo boxes."""
        areas = sorted(self.city.get_areas())
        self.source_combo['values'] = areas
        self.dest_combo['values'] = areas
    
    def find_route(self):
        """Find the optimal route between source and destination."""
        source = self.source_var.get()
        destination = self.destination_var.get()
        
        if not source or not destination:
            messagebox.showwarning("Input Required", 
                                 "Please select both source and destination areas.")
            return
        
        if source == destination:
            messagebox.showinfo("Same Location", 
                              "Source and destination are the same. Distance: 0 km")
            return
        
        try:
            # Find shortest path using Dijkstra's algorithm
            path, distance = self.dijkstra.find_shortest_path(source, destination)
            
            if not path:
                messagebox.showerror("No Route Found", 
                                   "No route found between the selected areas.")
                return
            
            self.route_result = (path, distance)
            self.display_route_info(path, distance)
            self.draw_city_map(path)
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def display_route_info(self, path: List[str], distance: float):
        """Display route information in the text area."""
        self.route_text.config(state='normal')
        self.route_text.delete(1.0, tk.END)
        
        route_info = f"""
🚗 OPTIMAL ROUTE FOUND
{'='*50}

📍 Route Details:
• Source: {path[0]}
• Destination: {path[-1]}
• Total Distance: {distance:.2f} km
• Number of Stops: {len(path) - 1}

🗺️ Route Path:
"""
        
        for i, area in enumerate(path):
            if i == 0:
                route_info += f"   {i+1}. {area} (START)\n"
            elif i == len(path) - 1:
                route_info += f"   {i+1}. {area} (DESTINATION)\n"
            else:
                route_info += f"   {i+1}. {area}\n"

            # Show per-edge distances separately
            if i < len(path) - 1:
                nxt = path[i + 1]
                w = self.city.graph[area][nxt]
                route_info += f"       └─ {w:.2f} km to {nxt}\n"
        
        route_info += f"""
📊 Algorithm Information:
• Algorithm Used: Dijkstra's Algorithm
• Time Complexity: O((V + E) log V)
• Space Complexity: O(V)
• Guarantees: Shortest path (optimal solution)

🏙️ Area Information:
"""
        
        for area in path:
            info = self.city.get_area_info(area)
            route_info += f"• {area}: {info['type'].title()} area, Population: {info['population']}\n"
        
        self.route_text.insert(tk.END, route_info)
        self.route_text.config(state='disabled')
    
    def draw_city_map(self, highlight_path: List[str] = None):
        """Draw the city map with optional route highlighting."""
        self.fig.clear()
        ax = self.fig.add_subplot(111)
        
        # Create NetworkX graph
        G = nx.Graph()
        
        # Add nodes and edges
        for area, neighbors in self.city.graph.items():
            G.add_node(area)
            for neighbor, weight in neighbors.items():
                if not G.has_edge(area, neighbor):
                    G.add_edge(area, neighbor, weight=weight)
        
        # Get node positions
        pos = {}
        for area, info in self.city.area_info.items():
            pos[area] = (info['x'], info['y'])
        
        # Draw the graph (explicitly target our axes)
        nx.draw_networkx_nodes(G, pos, node_color='lightblue', 
                              node_size=500, alpha=0.8, ax=ax)
        nx.draw_networkx_labels(G, pos, font_size=8, font_weight='bold', ax=ax)
        
        # Draw edges
        nx.draw_networkx_edges(G, pos, alpha=0.5, edge_color='gray', ax=ax)
        
        # Highlight route if provided
        if highlight_path:
            route_edges = [(highlight_path[i], highlight_path[i+1]) 
                          for i in range(len(highlight_path)-1)]
            nx.draw_networkx_edges(G, pos, edgelist=route_edges, 
                                  edge_color='red', width=3, alpha=0.8, ax=ax)
            
            # Highlight route nodes
            nx.draw_networkx_nodes(G, pos, nodelist=highlight_path, 
                                  node_color='red', node_size=600, alpha=0.9, ax=ax)
        
        # Add edge weights (optional)
        if self.show_weights_var.get():
            edge_labels = {e: f"{w:.2f}" for e, w in nx.get_edge_attributes(G, 'weight').items()}
            nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=7, ax=ax)
        
        ax.set_title("Smart City Map - Route Visualization", fontsize=14, fontweight='bold')
        ax.axis('off')
        
        # Add legend
        legend_text = "Legend:\n• Blue nodes: City areas\n• Gray lines: Roads\n• Red path: Optimal route"
        ax.text(0.02, 0.98, legend_text, transform=ax.transAxes, 
               fontsize=10, verticalalignment='top',
               bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        self.canvas.draw_idle()

def main():
    """Main function to run the application."""
    root = tk.Tk()
    app = SmartCityRouteOptimizer(root)
    root.mainloop()

if __name__ == "__main__":
    main()
