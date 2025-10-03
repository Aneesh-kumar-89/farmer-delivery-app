#!/usr/bin/env python3
"""
Simple script to test if all imports work correctly
Run this to validate the backend code structure
"""

import sys
import os

# Add the app directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

def test_imports():
    """Test all critical imports"""
    print("Testing Backend Imports...")
    
    try:
        # Test core modules
        print("Testing core modules...")
        import app.config
        import app.database
        print("  Config and Database modules OK")
        
        # Test models
        print("Testing models...")
        from app.models import User, Product, Order, Delivery
        print("  All models imported successfully")
        
        # Test schemas
        print("Testing schemas...")
        import app.schemas
        print("  Schemas module OK")
        
        # Test auth
        print("Testing auth module...")
        import app.auth
        print("  Auth module OK")
        
        # Test routers
        print("Testing routers...")
        from app.routers import auth, farmers, customers, delivery, admin
        print("  All routers imported successfully")
        
        # Test main app
        print("Testing main application...")
        import app.main
        print("  Main application module OK")
        
        print("\nAll imports successful! Backend code structure is valid.")
        return True
        
    except ImportError as e:
        print(f"\nImport Error: {e}")
        return False
    except Exception as e:
        print(f"\nUnexpected Error: {e}")
        return False

if __name__ == "__main__":
    print("Starting Backend Code Validation...\n")
    
    success = test_imports()
    
    if success:
        print("SUCCESS: All tests passed! Backend code is ready.")
    else:
        print("FAILED: Some imports failed. Check errors above.")
        sys.exit(1)
