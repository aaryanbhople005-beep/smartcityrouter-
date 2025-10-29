#!/usr/bin/env python3
"""
Smart City Route Optimizer - Main Application
Using Dijkstra's Algorithm for shortest path finding

Author: DAA Lab Project
Course: Design and Analysis of Algorithms
"""

import sys
import os
from gui import main as gui_main

def print_banner():
    """Print application banner."""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                🏙️ SMART CITY ROUTE OPTIMIZER                ║
║                                                              ║
║              Using Dijkstra's Algorithm                      ║
║                                                              ║
║  Features:                                                   ║
║  • Interactive GUI for route planning                        ║
║  • Visual city map with route highlighting                   ║
║  • Real-time shortest path calculation                       ║
║  • Support for weighted edges (distance/time)                ║
║  • City statistics and area information                      ║
║                                                              ║
║  Real-world Applications:                                   ║
║  • Emergency services routing                                ║
║  • Public transportation optimization                        ║
║  • Delivery and logistics                                    ║
║  • Traffic management systems                                ║
╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_dependencies():
    """Check if all required dependencies are installed."""
    required_packages = ['tkinter', 'matplotlib', 'numpy', 'networkx']
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'tkinter':
                import tkinter
            elif package == 'matplotlib':
                import matplotlib
            elif package == 'numpy':
                import numpy
            elif package == 'networkx':
                import networkx
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   • {package}")
        print("\n📦 Please install missing packages using:")
        print("   pip install -r requirements.txt")
        return False
    
    print("✅ All dependencies are installed!")
    return True

def main():
    """Main function to run the Smart City Route Optimizer."""
    print_banner()
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    print("🚀 Starting Smart City Route Optimizer...")
    print("📱 GUI will open in a new window...")
    print("=" * 60)
    
    try:
        # Launch the GUI application
        gui_main()
    except KeyboardInterrupt:
        print("\n👋 Application closed by user.")
    except Exception as e:
        print(f"❌ Error running application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
