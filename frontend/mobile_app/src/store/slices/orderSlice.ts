import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit';
import { ordersAPI } from '../../services/api';

export interface OrderItem {
  id: number;
  product_id: number;
  quantity: number;
  unit_price: number;
  total_price: number;
  special_instructions?: string;
  product?: any;
}

export interface Order {
  id: number;
  order_number: string;
  customer_id: number;
  status: string;
  payment_status: string;
  delivery_type: string;
  subtotal: number;
  delivery_fee: number;
  tax_amount: number;
  total_amount: number;
  delivery_address?: string;
  delivery_city?: string;
  delivery_state?: string;
  delivery_postal_code?: string;
  delivery_instructions?: string;
  requested_delivery_time?: string;
  estimated_delivery_time?: string;
  actual_delivery_time?: string;
  customer_notes?: string;
  created_at: string;
  updated_at?: string;
  customer?: any;
  order_items: OrderItem[];
}

interface OrderState {
  orders: Order[];
  selectedOrder: Order | null;
  cart: {
    items: Array<{
      product_id: number;
      quantity: number;
      special_instructions?: string;
      product?: any;
    }>;
    delivery_type: 'pickup' | 'delivery';
    delivery_address?: string;
    delivery_city?: string;
    delivery_state?: string;
    delivery_postal_code?: string;
    delivery_instructions?: string;
    requested_delivery_time?: string;
    customer_notes?: string;
  };
  isLoading: boolean;
  error: string | null;
}

const initialState: OrderState = {
  orders: [],
  selectedOrder: null,
  cart: {
    items: [],
    delivery_type: 'delivery',
  },
  isLoading: false,
  error: null,
};

// Async thunks
export const createOrder = createAsyncThunk(
  'orders/createOrder',
  async ({ orderData, token }: { orderData: any; token: string }, { rejectWithValue }) => {
    try {
      const response = await ordersAPI.createOrder(orderData, token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to create order');
    }
  }
);

export const fetchOrders = createAsyncThunk(
  'orders/fetchOrders',
  async ({ params, token }: { params?: any; token: string }, { rejectWithValue }) => {
    try {
      const response = await ordersAPI.getOrders(params, token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch orders');
    }
  }
);

export const fetchOrderById = createAsyncThunk(
  'orders/fetchOrderById',
  async ({ id, token }: { id: number; token: string }, { rejectWithValue }) => {
    try {
      const response = await ordersAPI.getOrderById(id, token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch order');
    }
  }
);

export const updateOrder = createAsyncThunk(
  'orders/updateOrder',
  async ({ id, orderData, token }: { id: number; orderData: any; token: string }, { rejectWithValue }) => {
    try {
      const response = await ordersAPI.updateOrder(id, orderData, token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to update order');
    }
  }
);

export const cancelOrder = createAsyncThunk(
  'orders/cancelOrder',
  async ({ id, token }: { id: number; token: string }, { rejectWithValue }) => {
    try {
      await ordersAPI.cancelOrder(id, token);
      return id;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to cancel order');
    }
  }
);

const orderSlice = createSlice({
  name: 'orders',
  initialState,
  reducers: {
    clearError: (state) => {
      state.error = null;
    },
    
    // Cart management
    addToCart: (state, action: PayloadAction<{ product: any; quantity: number; special_instructions?: string }>) => {
      const { product, quantity, special_instructions } = action.payload;
      const existingItemIndex = state.cart.items.findIndex(item => item.product_id === product.id);
      
      if (existingItemIndex >= 0) {
        state.cart.items[existingItemIndex].quantity += quantity;
        if (special_instructions) {
          state.cart.items[existingItemIndex].special_instructions = special_instructions;
        }
      } else {
        state.cart.items.push({
          product_id: product.id,
          quantity,
          special_instructions,
          product,
        });
      }
    },
    
    removeFromCart: (state, action: PayloadAction<number>) => {
      state.cart.items = state.cart.items.filter(item => item.product_id !== action.payload);
    },
    
    updateCartItem: (state, action: PayloadAction<{ product_id: number; quantity: number; special_instructions?: string }>) => {
      const { product_id, quantity, special_instructions } = action.payload;
      const itemIndex = state.cart.items.findIndex(item => item.product_id === product_id);
      
      if (itemIndex >= 0) {
        if (quantity <= 0) {
          state.cart.items.splice(itemIndex, 1);
        } else {
          state.cart.items[itemIndex].quantity = quantity;
          if (special_instructions !== undefined) {
            state.cart.items[itemIndex].special_instructions = special_instructions;
          }
        }
      }
    },
    
    updateCartDeliveryInfo: (state, action: PayloadAction<Partial<typeof initialState.cart>>) => {
      state.cart = { ...state.cart, ...action.payload };
    },
    
    clearCart: (state) => {
      state.cart = {
        items: [],
        delivery_type: 'delivery',
      };
    },
    
    setSelectedOrder: (state, action: PayloadAction<Order | null>) => {
      state.selectedOrder = action.payload;
    },
  },
  extraReducers: (builder) => {
    builder
      // Create order
      .addCase(createOrder.pending, (state) => {
        state.isLoading = true;
        state.error = null;
      })
      .addCase(createOrder.fulfilled, (state, action) => {
        state.isLoading = false;
        state.orders.unshift(action.payload);
        // Clear cart after successful order
        state.cart = {
          items: [],
          delivery_type: 'delivery',
        };
      })
      .addCase(createOrder.rejected, (state, action) => {
        state.isLoading = false;
        state.error = action.payload as string;
      })
      
      // Fetch orders
      .addCase(fetchOrders.pending, (state) => {
        state.isLoading = true;
        state.error = null;
      })
      .addCase(fetchOrders.fulfilled, (state, action) => {
        state.isLoading = false;
        state.orders = action.payload;
      })
      .addCase(fetchOrders.rejected, (state, action) => {
        state.isLoading = false;
        state.error = action.payload as string;
      })
      
      // Fetch order by ID
      .addCase(fetchOrderById.pending, (state) => {
        state.isLoading = true;
        state.error = null;
      })
      .addCase(fetchOrderById.fulfilled, (state, action) => {
        state.isLoading = false;
        state.selectedOrder = action.payload;
      })
      .addCase(fetchOrderById.rejected, (state, action) => {
        state.isLoading = false;
        state.error = action.payload as string;
      })
      
      // Update order
      .addCase(updateOrder.fulfilled, (state, action) => {
        const index = state.orders.findIndex(order => order.id === action.payload.id);
        if (index >= 0) {
          state.orders[index] = action.payload;
        }
        if (state.selectedOrder?.id === action.payload.id) {
          state.selectedOrder = action.payload;
        }
      })
      
      // Cancel order
      .addCase(cancelOrder.fulfilled, (state, action) => {
        const index = state.orders.findIndex(order => order.id === action.payload);
        if (index >= 0) {
          state.orders[index].status = 'cancelled';
        }
        if (state.selectedOrder?.id === action.payload) {
          state.selectedOrder.status = 'cancelled';
        }
      });
  },
});

export const {
  clearError,
  addToCart,
  removeFromCart,
  updateCartItem,
  updateCartDeliveryInfo,
  clearCart,
  setSelectedOrder,
} = orderSlice.actions;

export default orderSlice.reducer;
