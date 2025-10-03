import React from 'react';
import { View, StyleSheet, ScrollView } from 'react-native';
import { Card, Title, Paragraph, Button } from 'react-native-paper';
import { useNavigation } from '@react-navigation/native';
import { MaterialCommunityIcons } from '@expo/vector-icons';

const RoleSelectionScreen: React.FC = () => {
  const navigation = useNavigation();

  const roles = [
    {
      key: 'customer',
      title: 'Customer',
      description: 'Browse and order fresh produce from local farmers',
      icon: 'account',
      color: '#4CAF50',
    },
    {
      key: 'farmer',
      title: 'Farmer',
      description: 'List your products and manage orders',
      icon: 'fruit-grapes',
      color: '#FF9800',
    },
    {
      key: 'delivery_agent',
      title: 'Delivery Agent',
      description: 'Deliver orders and earn money',
      icon: 'truck-delivery',
      color: '#2196F3',
    },
  ];

  const handleRoleSelect = (role: string) => {
    navigation.navigate('Login' as never, { role } as never);
  };

  return (
    <ScrollView style={styles.container}>
      <View style={styles.header}>
        <Title style={styles.title}>Welcome to Farmer Delivery</Title>
        <Paragraph style={styles.subtitle}>
          Choose your role to get started
        </Paragraph>
      </View>

      <View style={styles.rolesContainer}>
        {roles.map((role) => (
          <Card key={role.key} style={styles.roleCard}>
            <Card.Content style={styles.cardContent}>
              <MaterialCommunityIcons
                name={role.icon as any}
                size={48}
                color={role.color}
                style={styles.icon}
              />
              <Title style={styles.roleTitle}>{role.title}</Title>
              <Paragraph style={styles.roleDescription}>
                {role.description}
              </Paragraph>
              <Button
                mode="contained"
                onPress={() => handleRoleSelect(role.key)}
                style={[styles.button, { backgroundColor: role.color }]}
                contentStyle={styles.buttonContent}
              >
                Continue as {role.title}
              </Button>
            </Card.Content>
          </Card>
        ))}
      </View>
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f5f5',
  },
  header: {
    padding: 24,
    alignItems: 'center',
    marginTop: 60,
  },
  title: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#2E7D32',
    marginBottom: 8,
  },
  subtitle: {
    fontSize: 16,
    color: '#666',
    textAlign: 'center',
  },
  rolesContainer: {
    padding: 16,
  },
  roleCard: {
    marginBottom: 16,
    elevation: 4,
  },
  cardContent: {
    alignItems: 'center',
    padding: 24,
  },
  icon: {
    marginBottom: 16,
  },
  roleTitle: {
    fontSize: 20,
    fontWeight: 'bold',
    marginBottom: 8,
  },
  roleDescription: {
    textAlign: 'center',
    color: '#666',
    marginBottom: 20,
  },
  button: {
    width: '100%',
  },
  buttonContent: {
    paddingVertical: 8,
  },
});

export default RoleSelectionScreen;
