import React from 'react';
import { createNativeStackNavigator } from '@react-navigation/native-stack';

// Placeholder screens - you can implement these later
const AvailableScreen = () => <div>Available Orders Screen</div>;
const MyDeliveriesScreen = () => <div>My Deliveries Screen</div>;
const ProfileScreen = () => <div>Profile Screen</div>;

const Stack = createNativeStackNavigator();

const DeliveryNavigator: React.FC = () => {
  return (
    <Stack.Navigator>
      <Stack.Screen name="Available" component={AvailableScreen} />
      <Stack.Screen name="MyDeliveries" component={MyDeliveriesScreen} />
      <Stack.Screen name="Profile" component={ProfileScreen} />
    </Stack.Navigator>
  );
};

export default DeliveryNavigator;
