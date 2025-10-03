#!/usr/bin/env python3
"""
Simple runner for the Farmer Delivery App with SQLite
This script sets up and runs the application with minimal dependencies
"""

import sys
import os
import subprocess

def install_dependencies():
    """Install minimal dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", 
            "fastapi", "uvicorn[standard]", "sqlalchemy", 
            "python-multipart", "python-dotenv"
        ])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def run_app():
    """Run the FastAPI application"""
    print("🚀 Starting Farmer Delivery App...")
    print("📊 Using SQLite database")
    print("🌐 API will be available at: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("❤️  Health Check: http://localhost:8000/health")
    print("\n" + "="*50)
    
    try:
        # Change to app directory
        app_dir = os.path.join(os.path.dirname(__file__), "app")
        os.chdir(app_dir)
        
        # Run the application
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "main_sqlite:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ])
    except KeyboardInterrupt:
        print("\n🛑 Application stopped by user")
    except Exception as e:
        print(f"❌ Error running application: {e}")

def main():
    print("🌾 Farmer Delivery App - Simple Runner")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        sys.exit(1)
    
    print(f"✅ Python {sys.version.split()[0]} detected")
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies. Please install manually:")
        print("pip install fastapi uvicorn sqlalchemy python-multipart python-dotenv")
        sys.exit(1)
    
    # Run the app
    run_app()

if __name__ == "__main__":
    main()
