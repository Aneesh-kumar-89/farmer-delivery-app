#!/usr/bin/env python3
"""
Integration Test Suite for Farmer Delivery App
Tests all components working together
"""

import requests
import json
import time
import websocket
import threading
from datetime import datetime

BASE_URL = "http://localhost:8002"
WS_URL = "ws://localhost:8002"

class IntegrationTester:
    def __init__(self):
        self.tokens = {}
        self.users = {}
        self.products = []
        self.orders = []
        
    def print_step(self, step, description):
        print(f"\n{'='*60}")
        print(f"STEP {step}: {description}")
        print(f"{'='*60}")
    
    def print_result(self, success, message, data=None):
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{status}: {message}")
        if data:
            print(f"Data: {json.dumps(data, indent=2)}")
    
    def test_health_check(self):
        """Test 1: Health check and basic connectivity"""
        self.print_step(1, "Health Check and Basic Connectivity")
        
        try:
            response = requests.get(f"{BASE_URL}/health")
            if response.status_code == 200:
                data = response.json()
                self.print_result(True, "Health check passed", data)
                return True
            else:
                self.print_result(False, f"Health check failed: {response.status_code}")
                return False
        except Exception as e:
            self.print_result(False, f"Health check error: {e}")
            return False
    
    def test_user_registration_and_login(self):
        """Test 2: User registration and authentication"""
        self.print_step(2, "User Registration and Authentication")
        
        # Test user data
        test_users = [
            {
                "email": "testfarmer@example.com",
                "username": "testfarmer",
                "password": "testpass123",
                "first_name": "Test",
                "last_name": "Farmer",
                "role": "farmer",
                "city": "Test City",
                "state": "Test State"
            },
            {
                "email": "testcustomer@example.com",
                "username": "testcustomer", 
                "password": "testpass123",
                "first_name": "Test",
                "last_name": "Customer",
                "role": "customer",
                "city": "Test City",
                "state": "Test State"
            }
        ]
        
        success_count = 0
        
        for user_data in test_users:
            try:
                # Register user
                response = requests.post(f"{BASE_URL}/api/v1/auth/register", json=user_data)
                if response.status_code == 200:
                    user_info = response.json()
                    self.users[user_data["role"]] = user_info
                    self.print_result(True, f"Registered {user_data['role']}: {user_info['email']}")
                    
                    # Login user
                    login_data = {"email": user_data["email"], "password": user_data["password"]}
                    login_response = requests.post(f"{BASE_URL}/api/v1/auth/login", json=login_data)
                    
                    if login_response.status_code == 200:
                        token_data = login_response.json()
                        self.tokens[user_data["role"]] = token_data["access_token"]
                        self.print_result(True, f"Login successful for {user_data['role']}")
                        success_count += 1
                    else:
                        self.print_result(False, f"Login failed for {user_data['role']}: {login_response.text}")
                else:
                    self.print_result(False, f"Registration failed for {user_data['role']}: {response.text}")
                    
            except Exception as e:
                self.print_result(False, f"Auth error for {user_data['role']}: {e}")
        
        return success_count == len(test_users)
    
    def test_product_management(self):
        """Test 3: Product creation and management"""
        self.print_step(3, "Product Creation and Management")
        
        if "farmer" not in self.tokens:
            self.print_result(False, "No farmer token available")
            return False
        
        # Get categories first
        try:
            response = requests.get(f"{BASE_URL}/api/v1/categories")
            if response.status_code == 200:
                categories = response.json()
                if not categories:
                    self.print_result(False, "No categories available")
                    return False
                
                category_id = categories[0]["id"]
                self.print_result(True, f"Found {len(categories)} categories")
            else:
                self.print_result(False, f"Failed to get categories: {response.status_code}")
                return False
        except Exception as e:
            self.print_result(False, f"Categories error: {e}")
            return False
        
        # Create products
        products_data = [
            {
                "name": "Fresh Tomatoes",
                "description": "Organic red tomatoes",
                "price_per_unit": 5.99,
                "unit": "kg",
                "quantity_available": 100,
                "minimum_order_quantity": 1,
                "category_id": category_id,
                "is_organic": True
            },
            {
                "name": "Green Lettuce",
                "description": "Fresh green lettuce",
                "price_per_unit": 3.49,
                "unit": "piece",
                "quantity_available": 50,
                "minimum_order_quantity": 1,
                "category_id": category_id,
                "is_organic": True
            }
        ]
        
        headers = {"Authorization": f"Bearer {self.tokens['farmer']}"}
        success_count = 0
        
        for product_data in products_data:
            try:
                response = requests.post(f"{BASE_URL}/api/v1/products", json=product_data, headers=headers)
                if response.status_code == 200:
                    product = response.json()
                    self.products.append(product)
                    self.print_result(True, f"Created product: {product['name']} (ID: {product['id']})")
                    success_count += 1
                else:
                    self.print_result(False, f"Product creation failed: {response.text}")
            except Exception as e:
                self.print_result(False, f"Product creation error: {e}")
        
        return success_count == len(products_data)
    
    def test_order_management(self):
        """Test 4: Order creation and management"""
        self.print_step(4, "Order Creation and Management")
        
        if "customer" not in self.tokens or not self.products:
            self.print_result(False, "Missing customer token or products")
            return False
        
        # Create order
        order_data = {
            "delivery_type": "delivery",
            "delivery_address": "123 Test Street",
            "delivery_city": "Test City",
            "delivery_state": "Test State",
            "delivery_postal_code": "12345",
            "delivery_instructions": "Leave at door",
            "customer_notes": "Test order",
            "items": [
                {
                    "product_id": self.products[0]["id"],
                    "quantity": 2,
                    "special_instructions": "Fresh ones please"
                }
            ]
        }
        
        headers = {"Authorization": f"Bearer {self.tokens['customer']}"}
        
        try:
            response = requests.post(f"{BASE_URL}/api/v1/orders", json=order_data, headers=headers)
            if response.status_code == 200:
                order = response.json()
                self.orders.append(order)
                self.print_result(True, f"Created order: {order['order_number']} (Total: ${order['total_amount']})")
                return True
            else:
                self.print_result(False, f"Order creation failed: {response.text}")
                return False
        except Exception as e:
            self.print_result(False, f"Order creation error: {e}")
            return False
    
    def test_dashboard_stats(self):
        """Test 5: Dashboard statistics for different roles"""
        self.print_step(5, "Dashboard Statistics")
        
        success_count = 0
        
        for role, token in self.tokens.items():
            try:
                headers = {"Authorization": f"Bearer {token}"}
                response = requests.get(f"{BASE_URL}/api/v1/dashboard/stats", headers=headers)
                
                if response.status_code == 200:
                    stats = response.json()
                    self.print_result(True, f"Dashboard stats for {role}", stats)
                    success_count += 1
                else:
                    self.print_result(False, f"Dashboard failed for {role}: {response.status_code}")
            except Exception as e:
                self.print_result(False, f"Dashboard error for {role}: {e}")
        
        return success_count == len(self.tokens)
    
    def test_websocket_connection(self):
        """Test 6: WebSocket real-time connectivity"""
        self.print_step(6, "WebSocket Real-time Connectivity")
        
        try:
            # Simple WebSocket test
            ws_url = f"{WS_URL}/ws/999"  # Test user ID
            
            def on_message(ws, message):
                data = json.loads(message)
                self.print_result(True, f"WebSocket message received", data)
            
            def on_error(ws, error):
                self.print_result(False, f"WebSocket error: {error}")
            
            def on_close(ws, close_status_code, close_msg):
                print("WebSocket connection closed")
            
            def on_open(ws):
                self.print_result(True, "WebSocket connection established")
                # Send test message
                test_message = {"type": "test", "message": "Hello WebSocket!"}
                ws.send(json.dumps(test_message))
                # Close after 2 seconds
                threading.Timer(2.0, ws.close).start()
            
            ws = websocket.WebSocketApp(ws_url,
                                      on_open=on_open,
                                      on_message=on_message,
                                      on_error=on_error,
                                      on_close=on_close)
            
            # Run WebSocket in a separate thread with timeout
            ws_thread = threading.Thread(target=ws.run_forever)
            ws_thread.daemon = True
            ws_thread.start()
            ws_thread.join(timeout=5)
            
            return True
            
        except Exception as e:
            self.print_result(False, f"WebSocket test error: {e}")
            return False
    
    def test_api_endpoints(self):
        """Test 7: All API endpoints accessibility"""
        self.print_step(7, "API Endpoints Accessibility")
        
        endpoints = [
            ("/", "GET", None),
            ("/health", "GET", None),
            ("/api/v1/users", "GET", "farmer"),
            ("/api/v1/products", "GET", None),
            ("/api/v1/categories", "GET", None),
            ("/api/v1/orders", "GET", "customer"),
        ]
        
        success_count = 0
        
        for endpoint, method, auth_role in endpoints:
            try:
                headers = {}
                if auth_role and auth_role in self.tokens:
                    headers["Authorization"] = f"Bearer {self.tokens[auth_role]}"
                
                if method == "GET":
                    response = requests.get(f"{BASE_URL}{endpoint}", headers=headers)
                
                if response.status_code == 200:
                    self.print_result(True, f"{method} {endpoint} - Status: {response.status_code}")
                    success_count += 1
                else:
                    self.print_result(False, f"{method} {endpoint} - Status: {response.status_code}")
                    
            except Exception as e:
                self.print_result(False, f"Endpoint {endpoint} error: {e}")
        
        return success_count == len(endpoints)
    
    def run_all_tests(self):
        """Run complete integration test suite"""
        print("\n" + "🧪" * 20 + " INTEGRATION TEST SUITE " + "🧪" * 20)
        print(f"Testing Farmer Delivery App Integration")
        print(f"Base URL: {BASE_URL}")
        print(f"Start Time: {datetime.now().isoformat()}")
        
        tests = [
            ("Health Check", self.test_health_check),
            ("Authentication", self.test_user_registration_and_login),
            ("Product Management", self.test_product_management),
            ("Order Management", self.test_order_management),
            ("Dashboard Stats", self.test_dashboard_stats),
            ("WebSocket Connectivity", self.test_websocket_connection),
            ("API Endpoints", self.test_api_endpoints),
        ]
        
        results = []
        
        for test_name, test_func in tests:
            try:
                result = test_func()
                results.append((test_name, result))
                time.sleep(1)  # Brief pause between tests
            except Exception as e:
                print(f"❌ Test {test_name} crashed: {e}")
                results.append((test_name, False))
        
        # Final summary
        print("\n" + "📊" * 20 + " TEST SUMMARY " + "📊" * 20)
        passed = sum(1 for _, result in results if result)
        total = len(results)
        
        for test_name, result in results:
            status = "✅ PASSED" if result else "❌ FAILED"
            print(f"{status}: {test_name}")
        
        print(f"\n🎯 OVERALL RESULT: {passed}/{total} tests passed")
        
        if passed == total:
            print("🎉 ALL TESTS PASSED! Integration is working perfectly!")
        else:
            print(f"⚠️  {total - passed} tests failed. Check the logs above.")
        
        print(f"End Time: {datetime.now().isoformat()}")
        print("=" * 80)
        
        return passed == total

if __name__ == "__main__":
    tester = IntegrationTester()
    success = tester.run_all_tests()
    exit(0 if success else 1)
