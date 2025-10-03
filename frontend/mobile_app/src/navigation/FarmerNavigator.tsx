import React from 'react';
import { createNativeStackNavigator } from '@react-navigation/native-stack';

// Placeholder screens - you can implement these later
const ProductsScreen = () => <div>Products Screen</div>;
const OrdersScreen = () => <div>Orders Screen</div>;
const DashboardScreen = () => <div>Dashboard Screen</div>;
const ProfileScreen = () => <div>Profile Screen</div>;

const Stack = createNativeStackNavigator();

const FarmerNavigator: React.FC = () => {
  return (
    <Stack.Navigator>
      <Stack.Screen name="Products" component={ProductsScreen} />
      <Stack.Screen name="Orders" component={OrdersScreen} />
      <Stack.Screen name="Dashboard" component={DashboardScreen} />
      <Stack.Screen name="Profile" component={ProfileScreen} />
    </Stack.Navigator>
  );
};

export default FarmerNavigator;
