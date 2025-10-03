import React, { useState, useEffect } from 'react';
import { View, FlatList, StyleSheet, RefreshControl } from 'react-native';
import { Card, Title, Paragraph, Button, Chip, Searchbar, FAB } from 'react-native-paper';
import { useNavigation } from '@react-navigation/native';
import apiClient from '../../services/apiClient';

interface Product {
  id: number;
  name: string;
  description: string;
  price_per_unit: number;
  unit: string;
  quantity_available: number;
  farmer_id: number;
  is_organic: boolean;
  is_available: boolean;
}

const ProductListScreen: React.FC = () => {
  const navigation = useNavigation();
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');

  const loadProducts = async () => {
    try {
      const data = await apiClient.getProducts();
      setProducts(data);
    } catch (error) {
      console.error('Error loading products:', error);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    loadProducts();
  }, []);

  const onRefresh = () => {
    setRefreshing(true);
    loadProducts();
  };

  const addToCart = (product: Product) => {
    // Add to cart logic
    console.log('Adding to cart:', product);
  };

  const renderProduct = ({ item }: { item: Product }) => (
    <Card style={styles.card}>
      <Card.Content>
        <View style={styles.cardHeader}>
          <Title style={styles.productName}>{item.name}</Title>
          {item.is_organic && <Chip icon="leaf" style={styles.organicChip}>Organic</Chip>}
        </View>
        
        <Paragraph style={styles.description}>{item.description}</Paragraph>
        
        <View style={styles.priceRow}>
          <Title style={styles.price}>${item.price_per_unit}/{item.unit}</Title>
          <Paragraph style={styles.availability}>
            {item.quantity_available} {item.unit} available
          </Paragraph>
        </View>
      </Card.Content>
      
      <Card.Actions>
        <Button 
          mode="outlined" 
          onPress={() => navigation.navigate('ProductDetail' as never, { productId: item.id } as never)}
        >
          View Details
        </Button>
        <Button 
          mode="contained" 
          onPress={() => addToCart(item)}
          disabled={!item.is_available || item.quantity_available === 0}
        >
          Add to Cart
        </Button>
      </Card.Actions>
    </Card>
  );

  const filteredProducts = products.filter(product =>
    product.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
    product.description.toLowerCase().includes(searchQuery.toLowerCase())
  );

  return (
    <View style={styles.container}>
      <Searchbar
        placeholder="Search products..."
        onChangeText={setSearchQuery}
        value={searchQuery}
        style={styles.searchbar}
      />
      
      <FlatList
        data={filteredProducts}
        renderItem={renderProduct}
        keyExtractor={(item) => item.id.toString()}
        refreshControl={
          <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
        }
        contentContainerStyle={styles.listContainer}
      />
      
      <FAB
        style={styles.fab}
        icon="cart"
        onPress={() => navigation.navigate('Cart' as never)}
        label="Cart"
      />
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f5f5',
  },
  searchbar: {
    margin: 16,
    elevation: 4,
  },
  listContainer: {
    padding: 16,
  },
  card: {
    marginBottom: 16,
    elevation: 4,
  },
  cardHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 8,
  },
  productName: {
    flex: 1,
    fontSize: 18,
    fontWeight: 'bold',
  },
  organicChip: {
    backgroundColor: '#4CAF50',
  },
  description: {
    color: '#666',
    marginBottom: 12,
  },
  priceRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
  },
  price: {
    color: '#4CAF50',
    fontSize: 20,
    fontWeight: 'bold',
  },
  availability: {
    color: '#888',
    fontSize: 12,
  },
  fab: {
    position: 'absolute',
    margin: 16,
    right: 0,
    bottom: 0,
    backgroundColor: '#4CAF50',
  },
});

export default ProductListScreen;
