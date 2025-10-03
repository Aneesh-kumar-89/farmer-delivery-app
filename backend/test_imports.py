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
    print("🧪 Testing Backend Imports...")
    
    try:
        # Test core modules
        print("✓ Testing core modules...")
        import app.config
        import app.database
        print("  ✅ Config and Database modules OK")
        
        # Test models
        print("✓ Testing models...")
        from app.models import User, Product, Order, Delivery
        print("  ✅ All models imported successfully")
        
        # Test schemas
        print("✓ Testing schemas...")
        import app.schemas
        print("  ✅ Schemas module OK")
        
        # Test auth
        print("✓ Testing auth module...")
        import app.auth
        print("  ✅ Auth module OK")
        
        # Test routers
        print("✓ Testing routers...")
        from app.routers import auth, farmers, customers, delivery, admin
        print("  ✅ All routers imported successfully")
        
        # Test main app
        print("✓ Testing main application...")
        import app.main
        print("  ✅ Main application module OK")
        
        print("\n🎉 All imports successful! Backend code structure is valid.")
        return True
        
    except ImportError as e:
        print(f"\n❌ Import Error: {e}")
        return False
    except Exception as e:
        print(f"\n❌ Unexpected Error: {e}")
        return False

def test_model_relationships():
    """Test model relationships and basic structure"""
    print("\n🔗 Testing Model Relationships...")
    
    try:
        from app.models.user import User, UserRole
        from app.models.product import Product, ProductCategory
        from app.models.order import Order, OrderItem
        from app.models.delivery import Delivery
        
        # Check if enums are properly defined
        assert hasattr(UserRole, 'CUSTOMER')
        assert hasattr(UserRole, 'FARMER')
        assert hasattr(UserRole, 'DELIVERY_AGENT')
        assert hasattr(UserRole, 'ADMIN')
        
        print("  ✅ User roles properly defined")
        
        # Check model attributes
        user_attrs = ['id', 'email', 'username', 'role', 'products', 'orders']
        for attr in user_attrs:
            assert hasattr(User, attr), f"User missing attribute: {attr}"
        
        print("  ✅ User model attributes OK")
        
        product_attrs = ['id', 'name', 'price_per_unit', 'farmer_id', 'category_id']
        for attr in product_attrs:
            assert hasattr(Product, attr), f"Product missing attribute: {attr}"
            
        print("  ✅ Product model attributes OK")
        
        print("🎉 Model relationships test passed!")
        return True
        
    except Exception as e:
        print(f"❌ Model test failed: {e}")
        return False

def test_schema_validation():
    """Test schema imports and basic structure"""
    print("\n📋 Testing Schema Validation...")
    
    try:
        from app.schemas import (
            UserCreate, UserResponse, ProductCreate, ProductResponse,
            OrderCreate, OrderResponse, DeliveryResponse
        )
        
        print("  ✅ All main schemas imported")
        
        # Check if schemas have required fields
        user_create_fields = ['email', 'username', 'password', 'role']
        schema_annotations = UserCreate.__annotations__
        
        for field in user_create_fields:
            assert field in schema_annotations, f"UserCreate missing field: {field}"
            
        print("  ✅ Schema field validation OK")
        print("🎉 Schema validation test passed!")
        return True
        
    except Exception as e:
        print(f"❌ Schema test failed: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Starting Backend Code Validation...\n")
    
    # Run all tests
    tests = [
        test_imports,
        test_model_relationships, 
        test_schema_validation
    ]
    
    results = []
    for test in tests:
        results.append(test())
        print()
    
    # Summary
    passed = sum(results)
    total = len(results)
    
    print("=" * 50)
    print(f"📊 Test Summary: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Backend code is ready for deployment.")
        sys.exit(0)
    else:
        print("❌ Some tests failed. Please check the errors above.")
        sys.exit(1)
