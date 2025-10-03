# 📱 Mobile App Setup Guide
## React Native Farmer Delivery App

**Status**: Ready for setup and testing  
**Platform**: React Native with Expo  
**Backend**: Connected to http://localhost:8002  

---

## 🚀 **Quick Start (5 Minutes)**

### **Prerequisites**
- Node.js (v16 or higher)
- npm or yarn
- Expo CLI
- Your backend running on http://localhost:8002

### **Step 1: Install Dependencies**
```bash
# Navigate to mobile app directory
cd frontend/mobile_app

# Install all dependencies
npm install

# Install additional required packages
npm install @react-navigation/native @react-navigation/native-stack
npm install react-native-screens react-native-safe-area-context
npm install @react-navigation/bottom-tabs
npm install react-native-paper
npm install @reduxjs/toolkit react-redux
npm install axios
npm install @react-native-async-storage/async-storage
```

### **Step 2: Install Expo CLI (if not installed)**
```bash
# Install Expo CLI globally
npm install -g @expo/cli

# Or using yarn
yarn global add @expo/cli
```

### **Step 3: Start the Development Server**
```bash
# Start Expo development server
npx expo start

# Or if you have Expo CLI installed globally
expo start
```

### **Step 4: Run on Device/Simulator**
After running `expo start`, you'll see options:
- **Android**: Press `a` to open Android emulator
- **iOS**: Press `i` to open iOS simulator (Mac only)
- **Web**: Press `w` to open in web browser
- **Physical Device**: Scan QR code with Expo Go app

---

## 📋 **Complete Package.json Setup**

Create or update your `package.json`:

```json
{
  "name": "farmer-delivery-mobile",
  "version": "1.0.0",
  "main": "node_modules/expo/AppEntry.js",
  "scripts": {
    "start": "expo start",
    "android": "expo start --android",
    "ios": "expo start --ios",
    "web": "expo start --web"
  },
  "dependencies": {
    "expo": "~49.0.15",
    "expo-status-bar": "~1.6.0",
    "react": "18.2.0",
    "react-native": "0.72.6",
    "react-native-paper": "^5.10.6",
    "react-redux": "^8.1.3",
    "@reduxjs/toolkit": "^1.9.7",
    "@react-navigation/native": "^6.1.9",
    "@react-navigation/native-stack": "^6.9.17",
    "@react-navigation/bottom-tabs": "^6.5.11",
    "react-native-screens": "~3.22.0",
    "react-native-safe-area-context": "4.6.3",
    "axios": "^1.6.0",
    "@react-native-async-storage/async-storage": "1.18.2",
    "expo-secure-store": "~12.3.1"
  },
  "devDependencies": {
    "@babel/core": "^7.20.0",
    "@types/react": "~18.2.14",
    "typescript": "^5.1.3"
  }
}
```

---

## 🔧 **App Configuration Files**

### **app.json**
```json
{
  "expo": {
    "name": "Farmer Delivery",
    "slug": "farmer-delivery-app",
    "version": "1.0.0",
    "orientation": "portrait",
    "icon": "./assets/icon.png",
    "userInterfaceStyle": "light",
    "splash": {
      "image": "./assets/splash.png",
      "resizeMode": "contain",
      "backgroundColor": "#4CAF50"
    },
    "assetBundlePatterns": [
      "**/*"
    ],
    "ios": {
      "supportsTablet": true
    },
    "android": {
      "adaptiveIcon": {
        "foregroundImage": "./assets/adaptive-icon.png",
        "backgroundColor": "#4CAF50"
      }
    },
    "web": {
      "favicon": "./assets/favicon.png"
    }
  }
}
```

### **babel.config.js**
```javascript
module.exports = function(api) {
  api.cache(true);
  return {
    presets: ['babel-preset-expo'],
  };
};
```

---

## 🎯 **Testing Your Mobile App**

### **1. Backend Connection Test**
The app will automatically connect to your backend at `http://localhost:8002`. You should see:
- ✅ API health status in the app
- ✅ Real-time data from your backend
- ✅ Authentication working with test users

### **2. Test User Credentials**
```
Customer: customer@test.com / customer123
Farmer: farmer@test.com / farmer123
Admin: admin@test.com / admin123
```

### **3. Features to Test**
- **Login Screen**: Multi-role authentication
- **Product Browsing**: Real products from your API
- **Order Creation**: Complete order workflow
- **Dashboard**: Role-specific dashboards
- **Real-time Updates**: Live data synchronization

---

## 📱 **App Structure**

```
frontend/mobile_app/
├── App.tsx                     # Main app component
├── src/
│   ├── navigation/            # Navigation setup
│   │   ├── AppNavigator.tsx   # Main navigator
│   │   ├── AuthNavigator.tsx  # Auth flow
│   │   └── MainNavigator.tsx  # Authenticated app
│   ├── screens/              # All app screens
│   │   ├── auth/             # Login, register screens
│   │   ├── customer/         # Customer screens
│   │   ├── farmer/           # Farmer screens
│   │   └── LoadingScreen.tsx # Loading screen
│   ├── store/                # Redux store
│   │   ├── store.ts          # Store configuration
│   │   └── slices/           # Redux slices
│   ├── services/             # API services
│   │   └── apiClient.ts      # Backend API client
│   └── theme/                # App theming
│       └── theme.ts          # Material Design theme
├── package.json              # Dependencies
└── app.json                  # Expo configuration
```

---

## 🔄 **Development Workflow**

### **1. Start Backend**
```bash
# Terminal 1: Start your backend
cd backend
python integrated_app.py
```

### **2. Start Mobile App**
```bash
# Terminal 2: Start mobile app
cd frontend/mobile_app
expo start
```

### **3. Live Development**
- **Hot Reload**: Changes appear instantly
- **Debug**: Shake device to open debug menu
- **Logs**: View in Expo DevTools or terminal

---

## 📦 **Building for Production**

### **Development Build**
```bash
# Create development build
expo build:android
expo build:ios
```

### **Production Build**
```bash
# Build for app stores
eas build --platform android
eas build --platform ios
```

### **Web Version**
```bash
# Build web version
expo build:web
```

---

## 🛠 **Troubleshooting**

### **Common Issues**

#### **Metro bundler issues**
```bash
# Clear cache and restart
expo start --clear
```

#### **Dependency conflicts**
```bash
# Delete node_modules and reinstall
rm -rf node_modules
npm install
```

#### **iOS simulator not opening**
```bash
# Install iOS simulator (Mac only)
xcode-select --install
```

#### **Android emulator issues**
```bash
# Start Android emulator manually
emulator -avd Pixel_3a_API_30_x86
```

---

## 🎯 **Next Steps**

### **Immediate Actions**
1. **Install dependencies**: Run the npm install commands above
2. **Start development**: Use `expo start`
3. **Test on device**: Scan QR code with Expo Go app
4. **Login and test**: Use the test credentials provided

### **Customization**
1. **Branding**: Update colors in `src/theme/theme.ts`
2. **Features**: Add more screens in `src/screens/`
3. **API**: Extend `src/services/apiClient.ts`
4. **Navigation**: Modify `src/navigation/` files

### **Deployment**
1. **App Store**: Follow Expo's deployment guide
2. **Google Play**: Use EAS Build for production
3. **Internal Testing**: Use Expo's internal distribution

---

## 📞 **Support**

### **Resources**
- **Expo Docs**: https://docs.expo.dev/
- **React Navigation**: https://reactnavigation.org/
- **React Native Paper**: https://reactnativepaper.com/
- **Redux Toolkit**: https://redux-toolkit.js.org/

### **Your Backend API**
- **Health Check**: http://localhost:8002/health
- **API Docs**: http://localhost:8002/docs
- **WebSocket**: ws://localhost:8002/ws/{user_id}

**Your mobile app is ready to run! Follow the steps above to get started.** 📱✨
