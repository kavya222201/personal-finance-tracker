
"""
Main entry point for the Personal Finance Tracker application.
"""
import os
import sys
from finance_tracker.main import main

def ensure_data_directories():
    """Ensure required data directories exist."""
    os.makedirs("data/backup", exist_ok=True)
    os.makedirs("data/exports", exist_ok=True)

if __name__ == "__main__":
    # Ensure data directories exist
    ensure_data_directories()
    
    # Run the application
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting Personal Finance Tracker. Goodbye!")
        sys.exit(0)
