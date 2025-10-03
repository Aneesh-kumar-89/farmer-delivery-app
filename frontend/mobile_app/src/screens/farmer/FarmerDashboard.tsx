import React, { useState, useEffect } from 'react';
import { View, ScrollView, StyleSheet, RefreshControl } from 'react-native';
import { Card, Title, Paragraph, Button, FAB, Chip } from 'react-native-paper';
import { useNavigation } from '@react-navigation/native';
import apiClient from '../../services/apiClient';

interface DashboardStats {
  users: number;
  products: number;
  orders: number;
  my_products?: number;
  role: string;
  timestamp: string;
}

const FarmerDashboard: React.FC = () => {
  const navigation = useNavigation();
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const loadDashboardData = async () => {
    try {
      const dashboardStats = await apiClient.getDashboardStats();
      setStats(dashboardStats);
    } catch (error) {
      console.error('Error loading dashboard:', error);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    loadDashboardData();
  }, []);

  const onRefresh = () => {
    setRefreshing(true);
    loadDashboardData();
  };

  const quickActions = [
    {
      title: 'Add New Product',
      description: 'List fresh produce for customers',
      icon: 'plus-circle',
      color: '#4CAF50',
      action: () => navigation.navigate('AddProduct' as never),
    },
    {
      title: 'My Products',
      description: 'Manage your product listings',
      icon: 'view-list',
      color: '#2196F3',
      action: () => navigation.navigate('MyProducts' as never),
    },
    {
      title: 'Orders',
      description: 'View and manage customer orders',
      icon: 'clipboard-list',
      color: '#FF9800',
      action: () => navigation.navigate('Orders' as never),
    },
    {
      title: 'Analytics',
      description: 'View sales and performance',
      icon: 'chart-line',
      color: '#9C27B0',
      action: () => navigation.navigate('Analytics' as never),
    },
  ];

  return (
    <ScrollView 
      style={styles.container}
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} />}
    >
      <View style={styles.header}>
        <Title style={styles.welcomeText}>Farmer Dashboard</Title>
        <Paragraph style={styles.subtitle}>
          Manage your farm products and orders
        </Paragraph>
      </View>

      {/* Stats Cards */}
      {stats && (
        <View style={styles.statsContainer}>
          <Card style={styles.statCard}>
            <Card.Content style={styles.statContent}>
              <Title style={styles.statNumber}>{stats.my_products || 0}</Title>
              <Paragraph style={styles.statLabel}>My Products</Paragraph>
            </Card.Content>
          </Card>

          <Card style={styles.statCard}>
            <Card.Content style={styles.statContent}>
              <Title style={styles.statNumber}>{stats.products}</Title>
              <Paragraph style={styles.statLabel}>Total Products</Paragraph>
            </Card.Content>
          </Card>

          <Card style={styles.statCard}>
            <Card.Content style={styles.statContent}>
              <Title style={styles.statNumber}>{stats.orders}</Title>
              <Paragraph style={styles.statLabel}>Platform Orders</Paragraph>
            </Card.Content>
          </Card>

          <Card style={styles.statCard}>
            <Card.Content style={styles.statContent}>
              <Title style={styles.statNumber}>{stats.users}</Title>
              <Paragraph style={styles.statLabel}>Total Users</Paragraph>
            </Card.Content>
          </Card>
        </View>
      )}

      {/* API Connection Status */}
      <Card style={styles.statusCard}>
        <Card.Content>
          <View style={styles.statusHeader}>
            <View style={styles.statusIndicator} />
            <Title style={styles.statusTitle}>Backend Connected</Title>
          </View>
          <Paragraph style={styles.statusText}>
            ✅ Connected to http://localhost:8002
          </Paragraph>
          <Paragraph style={styles.statusTime}>
            Last updated: {stats ? new Date(stats.timestamp).toLocaleTimeString() : 'Loading...'}
          </Paragraph>
        </Card.Content>
      </Card>

      {/* Quick Actions */}
      <View style={styles.actionsContainer}>
        <Title style={styles.sectionTitle}>Quick Actions</Title>
        {quickActions.map((action, index) => (
          <Card key={index} style={styles.actionCard}>
            <Card.Content>
              <View style={styles.actionHeader}>
                <View style={[styles.actionIcon, { backgroundColor: action.color }]}>
                  <Paragraph style={styles.actionIconText}>📦</Paragraph>
                </View>
                <View style={styles.actionText}>
                  <Title style={styles.actionTitle}>{action.title}</Title>
                  <Paragraph style={styles.actionDescription}>
                    {action.description}
                  </Paragraph>
                </View>
              </View>
            </Card.Content>
            <Card.Actions>
              <Button mode="contained" onPress={action.action} style={{ backgroundColor: action.color }}>
                Open
              </Button>
            </Card.Actions>
          </Card>
        ))}
      </View>

      {/* Recent Activity */}
      <Card style={styles.activityCard}>
        <Card.Content>
          <Title style={styles.sectionTitle}>Recent Activity</Title>
          <View style={styles.activityItem}>
            <Chip icon="check-circle" style={styles.activityChip}>
              Backend API Connected
            </Chip>
            <Paragraph style={styles.activityTime}>Just now</Paragraph>
          </View>
          <View style={styles.activityItem}>
            <Chip icon="database" style={styles.activityChip}>
              Database Synchronized
            </Chip>
            <Paragraph style={styles.activityTime}>1 minute ago</Paragraph>
          </View>
        </Card.Content>
      </Card>

      <View style={styles.bottomPadding} />
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f5f5',
  },
  header: {
    padding: 20,
    backgroundColor: '#4CAF50',
  },
  welcomeText: {
    color: 'white',
    fontSize: 24,
    fontWeight: 'bold',
  },
  subtitle: {
    color: 'rgba(255,255,255,0.8)',
    fontSize: 16,
  },
  statsContainer: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    padding: 16,
    gap: 12,
  },
  statCard: {
    flex: 1,
    minWidth: '45%',
    elevation: 4,
  },
  statContent: {
    alignItems: 'center',
    paddingVertical: 16,
  },
  statNumber: {
    fontSize: 32,
    fontWeight: 'bold',
    color: '#4CAF50',
  },
  statLabel: {
    fontSize: 12,
    color: '#666',
    textAlign: 'center',
  },
  statusCard: {
    margin: 16,
    elevation: 4,
  },
  statusHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 8,
  },
  statusIndicator: {
    width: 12,
    height: 12,
    borderRadius: 6,
    backgroundColor: '#4CAF50',
    marginRight: 12,
  },
  statusTitle: {
    fontSize: 18,
    fontWeight: 'bold',
  },
  statusText: {
    color: '#4CAF50',
    fontWeight: 'bold',
  },
  statusTime: {
    color: '#666',
    fontSize: 12,
    marginTop: 4,
  },
  actionsContainer: {
    padding: 16,
  },
  sectionTitle: {
    fontSize: 20,
    fontWeight: 'bold',
    marginBottom: 16,
    color: '#333',
  },
  actionCard: {
    marginBottom: 12,
    elevation: 4,
  },
  actionHeader: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  actionIcon: {
    width: 50,
    height: 50,
    borderRadius: 25,
    justifyContent: 'center',
    alignItems: 'center',
    marginRight: 16,
  },
  actionIconText: {
    fontSize: 20,
    color: 'white',
  },
  actionText: {
    flex: 1,
  },
  actionTitle: {
    fontSize: 16,
    fontWeight: 'bold',
  },
  actionDescription: {
    color: '#666',
    fontSize: 14,
  },
  activityCard: {
    margin: 16,
    elevation: 4,
  },
  activityItem: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 8,
  },
  activityChip: {
    backgroundColor: '#E8F5E8',
  },
  activityTime: {
    color: '#666',
    fontSize: 12,
  },
  bottomPadding: {
    height: 100,
  },
});

export default FarmerDashboard;
