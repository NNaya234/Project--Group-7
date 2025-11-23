#!/usr/bin/env python
"""Setup script for Inventory Management System."""
import os
import sys
from pathlib import Path


def setup_directories():
    """Create necessary directories."""
    directories = [
        "data",
        "src",
        "tests",
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✓ Directory '{directory}' ready")


def check_python_version():
    """Check Python version."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"✗ Python 3.8+ required. Current: {version.major}.{version.minor}")
        sys.exit(1)
    print(f"✓ Python {version.major}.{version.minor} detected")


def check_dependencies():
    """Check if required packages are installed."""
    required = ["streamlit", "sqlite3"]
    missing = []
    
    for package in required:
        try:
            __import__(package)
            print(f"✓ {package} installed")
        except ImportError:
            missing.append(package)
            print(f"✗ {package} NOT installed")
    
    if missing:
        print(f"\nInstall missing packages:")
        print(f"  pip install {' '.join(missing)}")
        return False
    return True


def initialize_database():
    """Initialize the database."""
    try:
        from src.database import Database
        db = Database()
        print("✓ Database initialized successfully")
        return True
    except Exception as e:
        print(f"✗ Error initializing database: {e}")
        return False


def main():
    """Run setup."""
    print("=" * 50)
    print("Inventory Management System - Setup")
    print("=" * 50)
    
    print("\n1. Checking Python version...")
    check_python_version()
    
    print("\n2. Setting up directories...")
    setup_directories()
    
    print("\n3. Checking dependencies...")
    if not check_dependencies():
        print("\n⚠  Please install missing dependencies first")
        return
    
    print("\n4. Initializing database...")
    if initialize_database():
        print("\n" + "=" * 50)
        print("✓ Setup complete!")
        print("=" * 50)
        print("\nTo start the application, run:")
        print("  streamlit run app.py")
        print("\nTo run tests, run:")
        print("  pytest tests/ -v")
    else:
        print("\n⚠  Database initialization failed")


if __name__ == "__main__":
    main()
