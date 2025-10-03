import React from 'react';
import { createNativeStackNavigator } from '@react-navigation/native-stack';

// Placeholder screens - you can implement these later
const BrowseScreen = () => <div>Browse Products Screen</div>;
const OrdersScreen = () => <div>Orders Screen</div>;
const ProfileScreen = () => <div>Profile Screen</div>;

const Stack = createNativeStackNavigator();

const CustomerNavigator: React.FC = () => {
  return (
    <Stack.Navigator>
      <Stack.Screen name="Browse" component={BrowseScreen} />
      <Stack.Screen name="Orders" component={OrdersScreen} />
      <Stack.Screen name="Profile" component={ProfileScreen} />
    </Stack.Navigator>
  );
};

export default CustomerNavigator;
