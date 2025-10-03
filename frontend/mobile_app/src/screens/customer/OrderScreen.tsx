import React, { useState, useEffect } from 'react';
import { View, FlatList, StyleSheet, Alert } from 'react-native';
import { Card, Title, Paragraph, Button, Chip, FAB } from 'react-native-paper';
import { useNavigation } from '@react-navigation/native';
import apiClient from '../../services/apiClient';

interface Order {
  id: number;
  order_number: string;
  status: string;
  delivery_type: string;
  total_amount: number;
  delivery_address?: string;
  delivery_city?: string;
  created_at: string;
  order_items?: any[];
}

const OrderScreen: React.FC = () => {
  const navigation = useNavigation();
  const [orders, setOrders] = useState<Order[]>([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const loadOrders = async () => {
    try {
      const data = await apiClient.getOrders();
      setOrders(data);
    } catch (error) {
      console.error('Error loading orders:', error);
      Alert.alert('Error', 'Failed to load orders. Please check your connection.');
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    loadOrders();
  }, []);

  const onRefresh = () => {
    setRefreshing(true);
    loadOrders();
  };

  const getStatusColor = (status: string) => {
    switch (status.toLowerCase()) {
      case 'pending': return '#FF9800';
      case 'confirmed': return '#2196F3';
      case 'preparing': return '#9C27B0';
      case 'delivered': return '#4CAF50';
      case 'cancelled': return '#F44336';
      default: return '#666';
    }
  };

  const createTestOrder = async () => {
    try {
      Alert.alert(
        'Create Test Order',
        'This will create a test order with the available products.',
        [
          { text: 'Cancel', style: 'cancel' },
          { 
            text: 'Create', 
            onPress: async () => {
              try {
                // Get available products first
                const products = await apiClient.getProducts();
                if (products.length === 0) {
                  Alert.alert('No Products', 'No products available to order.');
                  return;
                }

                // Create order with first available product
                const orderData = {
                  delivery_type: 'delivery',
                  delivery_address: '123 Test Street',
                  delivery_city: 'Test City',
                  delivery_state: 'CA',
                  customer_notes: 'Test order from mobile app',
                  items: [
                    {
                      product_id: products[0].id,
                      quantity: 2
                    }
                  ]
                };

                const newOrder = await apiClient.createOrder(orderData);
                Alert.alert('Success', `Order ${newOrder.order_number} created successfully!`);
                loadOrders(); // Refresh the list
              } catch (error: any) {
                Alert.alert('Error', `Failed to create order: ${error.message}`);
              }
            }
          }
        ]
      );
    } catch (error) {
      console.error('Error creating test order:', error);
    }
  };

  const renderOrder = ({ item }: { item: Order }) => (
    <Card style={styles.orderCard}>
      <Card.Content>
        <View style={styles.orderHeader}>
          <Title style={styles.orderNumber}>{item.order_number}</Title>
          <Chip 
            style={[styles.statusChip, { backgroundColor: getStatusColor(item.status) }]}
            textStyle={styles.statusText}
          >
            {item.status.toUpperCase()}
          </Chip>
        </View>

        <View style={styles.orderDetails}>
          <Paragraph style={styles.orderInfo}>
            💰 Total: ${item.total_amount}
          </Paragraph>
          <Paragraph style={styles.orderInfo}>
            🚚 {item.delivery_type === 'delivery' ? 'Delivery' : 'Pickup'}
          </Paragraph>
          {item.delivery_address && (
            <Paragraph style={styles.orderInfo}>
              📍 {item.delivery_address}, {item.delivery_city}
            </Paragraph>
          )}
          <Paragraph style={styles.orderDate}>
            📅 {new Date(item.created_at).toLocaleDateString()} at {new Date(item.created_at).toLocaleTimeString()}
          </Paragraph>
        </View>
      </Card.Content>

      <Card.Actions>
        <Button 
          mode="outlined" 
          onPress={() => navigation.navigate('OrderDetails' as never, { orderId: item.id } as never)}
        >
          View Details
        </Button>
        {item.status === 'pending' && (
          <Button 
            mode="contained" 
            buttonColor="#F44336"
            onPress={() => Alert.alert('Cancel Order', 'Order cancellation feature coming soon!')}
          >
            Cancel
          </Button>
        )}
      </Card.Actions>
    </Card>
  );

  if (loading) {
    return (
      <View style={styles.centerContainer}>
        <Title>Loading orders...</Title>
      </View>
    );
  }

  return (
    <View style={styles.container}>
      {orders.length === 0 ? (
        <View style={styles.emptyContainer}>
          <Title style={styles.emptyTitle}>No Orders Yet</Title>
          <Paragraph style={styles.emptyText}>
            You haven't placed any orders yet. Browse products and place your first order!
          </Paragraph>
          <Button 
            mode="contained" 
            onPress={() => navigation.navigate('Products' as never)}
            style={styles.browseButton}
          >
            Browse Products
          </Button>
        </View>
      ) : (
        <FlatList
          data={orders}
          renderItem={renderOrder}
          keyExtractor={(item) => item.id.toString()}
          refreshing={refreshing}
          onRefresh={onRefresh}
          contentContainerStyle={styles.listContainer}
          showsVerticalScrollIndicator={false}
        />
      )}

      <FAB
        style={styles.fab}
        icon="plus"
        label="Test Order"
        onPress={createTestOrder}
      />
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f5f5',
  },
  centerContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    padding: 20,
  },
  emptyContainer: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    padding: 40,
  },
  emptyTitle: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#333',
    marginBottom: 16,
    textAlign: 'center',
  },
  emptyText: {
    fontSize: 16,
    color: '#666',
    textAlign: 'center',
    marginBottom: 24,
    lineHeight: 24,
  },
  browseButton: {
    backgroundColor: '#4CAF50',
    paddingHorizontal: 20,
  },
  listContainer: {
    padding: 16,
  },
  orderCard: {
    marginBottom: 16,
    elevation: 4,
    borderRadius: 12,
  },
  orderHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 12,
  },
  orderNumber: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#333',
    flex: 1,
  },
  statusChip: {
    borderRadius: 16,
  },
  statusText: {
    color: 'white',
    fontWeight: 'bold',
    fontSize: 12,
  },
  orderDetails: {
    marginBottom: 8,
  },
  orderInfo: {
    fontSize: 14,
    color: '#333',
    marginBottom: 4,
    lineHeight: 20,
  },
  orderDate: {
    fontSize: 12,
    color: '#888',
    marginTop: 8,
  },
  fab: {
    position: 'absolute',
    margin: 16,
    right: 0,
    bottom: 0,
    backgroundColor: '#4CAF50',
  },
});

export default OrderScreen;
