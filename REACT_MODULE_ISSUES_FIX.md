# 🔧 React Module Issues Fix Guide
## Resolving "Cannot find module" Errors

**Issue**: TypeScript/React module import errors in the mobile app  
**Status**: Fixable with proper setup  
**Time to Fix**: 5-10 minutes  

---

## 🚨 **Common Error Messages**

You might see these errors:
```
Cannot find module 'react' or its corresponding type declarations.
Cannot find module 'react-native' or its corresponding type declarations.
Cannot find module '@react-navigation/native' or its corresponding type declarations.
Cannot find module 'react-native-paper' or its corresponding type declarations.
Cannot find module '@reduxjs/toolkit' or its corresponding type declarations.
Cannot find module 'axios' or its corresponding type declarations.
```

---

## ✅ **Complete Fix Solution**

### **Step 1: Install All Required Dependencies**

```bash
# Navigate to mobile app directory
cd frontend/mobile_app

# Remove existing node_modules and package-lock
rm -rf node_modules
rm package-lock.json

# Install core React Native and Expo dependencies
npm install expo@~49.0.15
npm install react@18.2.0
npm install react-native@0.72.6
npm install expo-status-bar@~1.6.0

# Install navigation dependencies
npm install @react-navigation/native@^6.1.9
npm install @react-navigation/native-stack@^6.9.17
npm install @react-navigation/bottom-tabs@^6.5.11
npm install react-native-screens@~3.22.0
npm install react-native-safe-area-context@4.6.3

# Install UI and state management
npm install react-native-paper@^5.10.6
npm install react-redux@^8.1.3
npm install @reduxjs/toolkit@^1.9.7

# Install API and storage
npm install axios@^1.6.0
npm install @react-native-async-storage/async-storage@1.18.2
npm install expo-secure-store@~12.3.1

# Install TypeScript support
npm install --save-dev typescript@^5.1.3
npm install --save-dev @types/react@~18.2.14
npm install --save-dev @babel/core@^7.20.0
```

### **Step 2: Create/Update package.json**

Create this exact `package.json` file:

```json
{
  "name": "farmer-delivery-mobile",
  "version": "1.0.0",
  "main": "node_modules/expo/AppEntry.js",
  "scripts": {
    "start": "expo start",
    "android": "expo start --android",
    "ios": "expo start --ios",
    "web": "expo start --web",
    "eject": "expo eject"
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
  },
  "private": true
}
```

### **Step 3: Create TypeScript Configuration**

Create `tsconfig.json`:

```json
{
  "extends": "expo/tsconfig.base",
  "compilerOptions": {
    "strict": true,
    "jsx": "react-jsx",
    "allowSyntheticDefaultImports": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "moduleResolution": "node",
    "resolveJsonModule": true,
    "noEmit": true,
    "isolatedModules": true,
    "allowJs": true,
    "forceConsistentCasingInFileNames": true
  },
  "include": [
    "**/*.ts",
    "**/*.tsx",
    "**/*.js",
    "**/*.jsx"
  ],
  "exclude": [
    "node_modules"
  ]
}
```

### **Step 4: Create Babel Configuration**

Create `babel.config.js`:

```javascript
module.exports = function(api) {
  api.cache(true);
  return {
    presets: ['babel-preset-expo'],
    plugins: [
      'react-native-paper/babel',
      'react-native-reanimated/plugin'
    ]
  };
};
```

### **Step 5: Create Metro Configuration**

Create `metro.config.js`:

```javascript
const { getDefaultConfig } = require('expo/metro-config');

const config = getDefaultConfig(__dirname);

module.exports = config;
```

---

## 🔧 **Fix Specific Import Issues**

### **Issue 1: React/React Native Imports**

**Problem**: `Cannot find module 'react'`

**Fix**: Update imports in your files:

```typescript
// ✅ Correct imports
import React from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { Button, Card } from 'react-native-paper';
```

### **Issue 2: Navigation Imports**

**Problem**: `Cannot find module '@react-navigation/native'`

**Fix**: Ensure proper navigation setup:

```typescript
// ✅ Correct navigation imports
import { NavigationContainer } from '@react-navigation/native';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
```

### **Issue 3: Redux Imports**

**Problem**: `Cannot find module '@reduxjs/toolkit'`

**Fix**: Correct Redux setup:

```typescript
// ✅ Correct Redux imports
import { configureStore } from '@reduxjs/toolkit';
import { useSelector, useDispatch } from 'react-redux';
import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
```

### **Issue 4: API Client Imports**

**Problem**: `Cannot find module 'axios'`

**Fix**: Proper API setup:

```typescript
// ✅ Correct API imports
import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';
```

---

## 🛠 **Advanced Troubleshooting**

### **Clear All Caches**

```bash
# Clear npm cache
npm cache clean --force

# Clear Expo cache
expo start --clear

# Clear Metro cache
npx react-native start --reset-cache

# Clear watchman (if installed)
watchman watch-del-all
```

### **Reinstall Everything**

```bash
# Complete clean install
rm -rf node_modules
rm package-lock.json
rm yarn.lock
npm install
```

### **Check Node.js Version**

```bash
# Check Node version (should be 16+)
node --version

# Update Node if needed
nvm install 18
nvm use 18
```

---

## 📝 **Updated File Structure**

After fixing, your structure should look like:

```
frontend/mobile_app/
├── node_modules/              # ✅ All dependencies installed
├── src/
│   ├── navigation/
│   ├── screens/
│   ├── store/
│   ├── services/
│   └── theme/
├── App.tsx                    # ✅ No import errors
├── package.json               # ✅ All dependencies listed
├── tsconfig.json             # ✅ TypeScript config
├── babel.config.js           # ✅ Babel config
├── metro.config.js           # ✅ Metro config
└── app.json                  # ✅ Expo config
```

---

## ✅ **Verification Steps**

### **1. Check Dependencies**
```bash
# Verify all packages are installed
npm list --depth=0
```

### **2. TypeScript Check**
```bash
# Run TypeScript compiler
npx tsc --noEmit
```

### **3. Start Development Server**
```bash
# Start Expo (should work without errors)
expo start
```

### **4. Test Import Resolution**
Create a test file to verify imports:

```typescript
// test-imports.tsx
import React from 'react';
import { View, Text } from 'react-native';
import { Button } from 'react-native-paper';
import { useSelector } from 'react-redux';
import axios from 'axios';

// If this file has no red squiggles, imports are working!
export default function TestImports() {
  return (
    <View>
      <Text>All imports working!</Text>
      <Button mode="contained">Test Button</Button>
    </View>
  );
}
```

---

## 🚨 **If Issues Persist**

### **Alternative Solutions**

#### **Option 1: Use Yarn Instead of NPM**
```bash
# Remove npm files
rm -rf node_modules package-lock.json

# Install with Yarn
yarn install
```

#### **Option 2: Downgrade Dependencies**
```bash
# Use older, more stable versions
npm install react@17.0.2 react-native@0.68.2
```

#### **Option 3: Fresh Expo Project**
```bash
# Create new Expo project and copy files
npx create-expo-app FarmerDeliveryApp
cd FarmerDeliveryApp
# Copy your src/ folder to new project
```

---

## 📞 **Getting Help**

### **Common Commands for Debugging**

```bash
# Check what's installed
npm list react react-native

# Check for peer dependency issues
npm ls --depth=0

# Audit for vulnerabilities
npm audit

# Check Expo doctor
expo doctor
```

### **Resources**
- **Expo Troubleshooting**: https://docs.expo.dev/troubleshooting/
- **React Native Docs**: https://reactnative.dev/docs/troubleshooting
- **Stack Overflow**: Search for specific error messages

---

## 🎯 **Success Indicators**

You'll know the fix worked when:
- ✅ No red squiggly lines in VS Code
- ✅ `expo start` runs without errors
- ✅ TypeScript compilation succeeds
- ✅ App loads on device/simulator
- ✅ All imports resolve correctly

**Follow these steps and your React module issues will be resolved!** 🔧✨
