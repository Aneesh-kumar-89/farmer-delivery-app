# 🚀 How to Run Everything - Complete Guide
## Farmer Delivery App - All Components

**Status**: Ready to run all components  
**Time Required**: 10-15 minutes for full setup  
**Prerequisites**: Node.js, Python, Web browser  

---

## 🎯 **Quick Start (Choose Your Path)**

### **Option 1: Just Web Interface (0 minutes)**
```bash
# Open the professional e-commerce site immediately
start frontend\ecommerce_web\index.html
```
✅ **Works instantly** - No installation needed!

### **Option 2: Backend + Web (2 minutes)**
```bash
# Terminal 1: Start backend
cd backend
python integrated_app.py

# Terminal 2: Open web interface
start frontend\ecommerce_web\index.html
```

### **Option 3: Full Stack (15 minutes)**
Follow the complete guide below for all components.

---

## 📋 **Complete Setup Checklist**

### **✅ Prerequisites Check**
```bash
# Check Node.js (required for mobile/admin)
node --version
# Should be v16 or higher

# Check Python (required for backend)
python --version
# Should be 3.8 or higher

# Check npm
npm --version
```

**If missing:**
- **Node.js**: Download from https://nodejs.org/
- **Python**: Download from https://python.org/

---

## 🔧 **Step-by-Step Setup**

### **Step 1: Backend API Setup**
```bash
# Navigate to backend directory
cd backend

# Install Python dependencies (if not done)
pip install fastapi uvicorn sqlalchemy python-jose passlib python-multipart pydantic pydantic-settings email-validator

# Start the backend server
python integrated_app.py
```

**Expected Output:**
```
================================================================================
FARMER DELIVERY APP - FULLY INTEGRATED
================================================================================
All components integrated in single application
Multi-role authentication (Admin, Farmer, Customer)
Complete CRUD operations
Real-time WebSocket support
Sample data auto-created
================================================================================
Access Points:
   API Docs: http://localhost:8002/docs
   Health: http://localhost:8002/health
...
INFO:     Uvicorn running on http://0.0.0.0:8002 (Press CTRL+C to quit)
```

✅ **Verify**: Visit http://localhost:8002/health

### **Step 2: Web E-Commerce Interface**
```bash
# Open the professional e-commerce website
start frontend\ecommerce_web\index.html
```

**Features Available:**
- ✅ Professional e-commerce design
- ✅ Product browsing and search
- ✅ Shopping cart functionality
- ✅ User authentication
- ✅ Real-time backend connection

### **Step 3: Mobile App Setup**
```bash
# Navigate to mobile app
cd frontend\mobile_app

# Install dependencies
npm install

# Install Expo CLI globally (if not installed)
npm install -g @expo/cli

# Start development server
expo start
```

**Expected Output:**
```
Starting Metro Bundler
› Metro waiting on exp://192.168.1.100:19000
› Scan the QR code above with Expo Go (Android) or the Camera app (iOS)
```

### **Step 4: Admin Panel Setup**
```bash
# Navigate to admin panel
cd frontend\admin_panel

# Install dependencies
npm install

# Start development server
npm run dev
```

**Expected Output:**
```
Local:   http://localhost:3000/
Network: http://192.168.1.100:3000/
```

---

## 🌐 **Access Points Summary**

| Component | URL | Status | Features |
|-----------|-----|--------|----------|
| **Backend API** | http://localhost:8002 | ✅ Running | All endpoints, WebSocket |
| **API Docs** | http://localhost:8002/docs | ✅ Available | Interactive testing |
| **E-Commerce Web** | `frontend/ecommerce_web/index.html` | ✅ Ready | Professional shopping |
| **Mobile App** | Expo QR Code | ⚙️ Setup needed | Multi-role native app |
| **Admin Panel** | http://localhost:3000 | ⚙️ Setup needed | Management dashboard |

---

## 🧪 **Testing Your Setup**

### **1. Backend API Test**
```bash
# Test health endpoint
curl http://localhost:8002/health

# Expected response:
# {"status":"healthy","database":"connected","users":3,"products":1,"orders":1}
```

### **2. Web Interface Test**
1. Open `frontend/ecommerce_web/index.html`
2. Should show "✅ Connected!" status
3. Login with: `customer@test.com / customer123`
4. Browse products and add to cart

### **3. Mobile App Test**
1. Run `expo start` in mobile app directory
2. Scan QR code with Expo Go app
3. Login with test credentials
4. Navigate through different screens

### **4. Admin Panel Test**
1. Visit http://localhost:3000
2. Login with: `admin@test.com / admin123`
3. View dashboard and manage data

---

## 🔑 **Test User Credentials**

| Role | Email | Password | Access Level |
|------|-------|----------|--------------|
| **Customer** | customer@test.com | customer123 | Browse, order products |
| **Farmer** | farmer@test.com | farmer123 | Manage products, orders |
| **Admin** | admin@test.com | admin123 | Full platform access |
| **Delivery** | delivery@test.com | delivery123 | Delivery management |

---

## 🛠 **Troubleshooting Common Issues**

### **Backend Issues**

#### **Port 8002 already in use**
```bash
# Find process using port 8002
netstat -ano | findstr :8002

# Kill the process
taskkill /PID <PID> /F

# Or use different port
python integrated_app.py --port 8003
```

#### **Module not found errors**
```bash
# Install missing dependencies
pip install fastapi uvicorn sqlalchemy python-jose passlib python-multipart pydantic pydantic-settings email-validator
```

### **Mobile App Issues**

#### **Cannot find module errors**
```bash
# Clear cache and reinstall
rm -rf node_modules
npm install

# Clear Expo cache
expo start --clear
```

#### **Expo CLI not found**
```bash
# Install Expo CLI globally
npm install -g @expo/cli

# Or use npx
npx expo start
```

### **Web Interface Issues**

#### **Backend connection failed**
- Ensure backend is running on http://localhost:8002
- Check browser console for CORS errors
- Verify firewall/antivirus isn't blocking connections

#### **Products not loading**
- Check backend health: http://localhost:8002/health
- Verify sample data exists in database
- Check browser network tab for API errors

---

## 📱 **Mobile App Detailed Setup**

### **Install Dependencies**
```bash
cd frontend/mobile_app

# Core dependencies
npm install expo@~49.0.15
npm install react@18.2.0 react-native@0.72.6
npm install expo-status-bar@~1.6.0

# Navigation
npm install @react-navigation/native@^6.1.9
npm install @react-navigation/native-stack@^6.9.17
npm install @react-navigation/bottom-tabs@^6.5.11
npm install react-native-screens@~3.22.0
npm install react-native-safe-area-context@4.6.3

# UI and State
npm install react-native-paper@^5.10.6
npm install react-redux@^8.1.3
npm install @reduxjs/toolkit@^1.9.7

# API and Storage
npm install axios@^1.6.0
npm install @react-native-async-storage/async-storage@1.18.2
npm install expo-secure-store@~12.3.1

# Development
npm install --save-dev typescript@^5.1.3
npm install --save-dev @types/react@~18.2.14
npm install --save-dev @babel/core@^7.20.0
```

### **Run Mobile App**
```bash
# Start Expo development server
expo start

# Options:
# - Press 'a' for Android emulator
# - Press 'i' for iOS simulator (Mac only)
# - Press 'w' for web browser
# - Scan QR code with Expo Go app on phone
```

---

## 🖥️ **Admin Panel Detailed Setup**

### **Install Dependencies**
```bash
cd frontend/admin_panel

# Install all dependencies
npm install

# If you encounter issues, try:
npm install --legacy-peer-deps
```

### **Run Admin Panel**
```bash
# Start development server
npm run dev

# Or using Vite directly
npx vite

# Access at http://localhost:3000
```

---

## 🔄 **Development Workflow**

### **Recommended Terminal Setup**
```bash
# Terminal 1: Backend
cd backend
python integrated_app.py

# Terminal 2: Mobile App (optional)
cd frontend/mobile_app
expo start

# Terminal 3: Admin Panel (optional)
cd frontend/admin_panel
npm run dev

# Browser: Web Interface
# Open: frontend/ecommerce_web/index.html
```

### **Live Development Features**
- **Backend**: Auto-reload on file changes
- **Mobile**: Hot reload via Expo
- **Admin**: Hot module replacement via Vite
- **Web**: Manual refresh (static HTML)

---

## 📊 **System Architecture**

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Mobile App    │    │  Web Interface  │    │  Admin Panel    │
│  (React Native) │    │   (HTML/JS)     │    │   (React)       │
│  Port: Expo     │    │  Static File    │    │  Port: 3000     │
└─────────┬───────┘    └─────────┬───────┘    └─────────┬───────┘
          │                      │                      │
          └──────────────────────┼──────────────────────┘
                                 │
                    ┌─────────────┴───────────┐
                    │     Backend API         │
                    │     (FastAPI)           │
                    │   Port: 8002            │
                    │                         │
                    │  ┌─────────────────┐    │
                    │  │   SQLite DB     │    │
                    │  │   (Auto-created)│    │
                    │  └─────────────────┘    │
                    └─────────────────────────┘
```

---

## 🎯 **Success Indicators**

### **✅ Everything Working When:**
- Backend shows "Application startup complete"
- Web interface shows "✅ Connected!" 
- Mobile app loads without errors
- Admin panel displays dashboard
- All components can authenticate users
- Products display in all interfaces
- Real-time data flows between components

### **🔧 Need Help When:**
- Red error messages in terminals
- "Cannot connect" errors in browsers
- Module not found errors
- Port already in use errors
- Authentication failures

---

## 📞 **Quick Help Commands**

```bash
# Check what's running on ports
netstat -ano | findstr :8002
netstat -ano | findstr :3000

# Kill processes if needed
taskkill /PID <PID> /F

# Check Node/Python versions
node --version
python --version

# Clear all caches
npm cache clean --force
expo start --clear

# Restart everything fresh
# Ctrl+C in all terminals, then restart
```

---

## 🎉 **You're All Set!**

After following this guide, you'll have:
- ✅ **Professional e-commerce website** (instant access)
- ✅ **Complete backend API** with database
- ✅ **Mobile app** for iOS/Android
- ✅ **Admin dashboard** for management
- ✅ **Real-time integration** between all components

**Your complete Farmer Delivery ecosystem is now running! 🌾📱🚚**
