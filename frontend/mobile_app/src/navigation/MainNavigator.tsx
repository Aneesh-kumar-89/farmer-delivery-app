import React from 'react';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { useSelector } from 'react-redux';
import { MaterialCommunityIcons } from '@expo/vector-icons';

import { RootState } from '../store/store';
import CustomerNavigator from './CustomerNavigator';
import FarmerNavigator from './FarmerNavigator';
import DeliveryNavigator from './DeliveryNavigator';

const Tab = createBottomTabNavigator();

const MainNavigator: React.FC = () => {
  const { user } = useSelector((state: RootState) => state.auth);

  const getTabsForRole = () => {
    switch (user?.role) {
      case 'customer':
        return (
          <>
            <Tab.Screen
              name="Browse"
              component={CustomerNavigator}
              options={{
                tabBarIcon: ({ color, size }) => (
                  <MaterialCommunityIcons name="store" color={color} size={size} />
                ),
              }}
            />
            <Tab.Screen
              name="Orders"
              component={CustomerNavigator}
              options={{
                tabBarIcon: ({ color, size }) => (
                  <MaterialCommunityIcons name="clipboard-list" color={color} size={size} />
                ),
              }}
            />
            <Tab.Screen
              name="Profile"
              component={CustomerNavigator}
              options={{
                tabBarIcon: ({ color, size }) => (
                  <MaterialCommunityIcons name="account" color={color} size={size} />
                ),
              }}
            />
          </>
        );
      case 'farmer':
        return (
          <>
            <Tab.Screen
              name="Products"
              component={FarmerNavigator}
              options={{
                tabBarIcon: ({ color, size }) => (
                  <MaterialCommunityIcons name="fruit-grapes" color={color} size={size} />
                ),
              }}
            />
            <Tab.Screen
              name="Orders"
              component={FarmerNavigator}
              options={{
                tabBarIcon: ({ color, size }) => (
                  <MaterialCommunityIcons name="clipboard-list" color={color} size={size} />
                ),
              }}
            />
            <Tab.Screen
              name="Dashboard"
              component={FarmerNavigator}
              options={{
                tabBarIcon: ({ color, size }) => (
                  <MaterialCommunityIcons name="view-dashboard" color={color} size={size} />
                ),
              }}
            />
            <Tab.Screen
              name="Profile"
              component={FarmerNavigator}
              options={{
                tabBarIcon: ({ color, size }) => (
                  <MaterialCommunityIcons name="account" color={color} size={size} />
                ),
              }}
            />
          </>
        );
      case 'delivery_agent':
        return (
          <>
            <Tab.Screen
              name="Available"
              component={DeliveryNavigator}
              options={{
                tabBarIcon: ({ color, size }) => (
                  <MaterialCommunityIcons name="truck-delivery" color={color} size={size} />
                ),
              }}
            />
            <Tab.Screen
              name="MyDeliveries"
              component={DeliveryNavigator}
              options={{
                tabBarIcon: ({ color, size }) => (
                  <MaterialCommunityIcons name="map-marker-path" color={color} size={size} />
                ),
              }}
            />
            <Tab.Screen
              name="Profile"
              component={DeliveryNavigator}
              options={{
                tabBarIcon: ({ color, size }) => (
                  <MaterialCommunityIcons name="account" color={color} size={size} />
                ),
              }}
            />
          </>
        );
      default:
        return null;
    }
  };

  return (
    <Tab.Navigator
      screenOptions={{
        headerShown: false,
        tabBarActiveTintColor: '#4CAF50',
        tabBarInactiveTintColor: 'gray',
        tabBarStyle: {
          backgroundColor: 'white',
          borderTopWidth: 1,
          borderTopColor: '#e0e0e0',
        },
      }}
    >
      {getTabsForRole()}
    </Tab.Navigator>
  );
};

export default MainNavigator;
