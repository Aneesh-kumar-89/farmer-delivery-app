import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit';
import { deliveryAPI } from '../../services/api';

export interface Delivery {
  id: number;
  order_id: number;
  delivery_agent_id?: number;
  status: string;
  current_latitude?: string;
  current_longitude?: string;
  assigned_at: string;
  picked_up_at?: string;
  estimated_delivery_at?: string;
  delivered_at?: string;
  delivery_notes?: string;
  delivery_proof_image?: string;
  customer_rating?: number;
  customer_feedback?: string;
  delivery_fee: number;
  created_at: string;
  updated_at?: string;
  order?: any;
  delivery_agent?: any;
}

interface DeliveryState {
  availableOrders: any[];
  myDeliveries: Delivery[];
  selectedDelivery: Delivery | null;
  isLoading: boolean;
  error: string | null;
  locationTracking: {
    isTracking: boolean;
    currentLocation: {
      latitude: number;
      longitude: number;
    } | null;
  };
}

const initialState: DeliveryState = {
  availableOrders: [],
  myDeliveries: [],
  selectedDelivery: null,
  isLoading: false,
  error: null,
  locationTracking: {
    isTracking: false,
    currentLocation: null,
  },
};

// Async thunks
export const fetchAvailableOrders = createAsyncThunk(
  'delivery/fetchAvailableOrders',
  async ({ params, token }: { params?: any; token: string }, { rejectWithValue }) => {
    try {
      const response = await deliveryAPI.getAvailableOrders(params, token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch available orders');
    }
  }
);

export const acceptOrder = createAsyncThunk(
  'delivery/acceptOrder',
  async ({ orderId, token }: { orderId: number; token: string }, { rejectWithValue }) => {
    try {
      const response = await deliveryAPI.acceptOrder(orderId, token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to accept order');
    }
  }
);

export const fetchMyDeliveries = createAsyncThunk(
  'delivery/fetchMyDeliveries',
  async ({ params, token }: { params?: any; token: string }, { rejectWithValue }) => {
    try {
      const response = await deliveryAPI.getMyDeliveries(params, token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch deliveries');
    }
  }
);

export const updateDeliveryStatus = createAsyncThunk(
  'delivery/updateDeliveryStatus',
  async ({ id, deliveryData, token }: { id: number; deliveryData: any; token: string }, { rejectWithValue }) => {
    try {
      const response = await deliveryAPI.updateDeliveryStatus(id, deliveryData, token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to update delivery status');
    }
  }
);

export const updateLocation = createAsyncThunk(
  'delivery/updateLocation',
  async ({ id, latitude, longitude, token }: { id: number; latitude: string; longitude: string; token: string }, { rejectWithValue }) => {
    try {
      const response = await deliveryAPI.updateLocation(id, latitude, longitude, token);
      return { id, latitude, longitude };
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to update location');
    }
  }
);

export const completeDelivery = createAsyncThunk(
  'delivery/completeDelivery',
  async ({ id, token }: { id: number; token: string }, { rejectWithValue }) => {
    try {
      const response = await deliveryAPI.completeDelivery(id, token);
      return id;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to complete delivery');
    }
  }
);

const deliverySlice = createSlice({
  name: 'delivery',
  initialState,
  reducers: {
    clearError: (state) => {
      state.error = null;
    },
    
    setSelectedDelivery: (state, action: PayloadAction<Delivery | null>) => {
      state.selectedDelivery = action.payload;
    },
    
    startLocationTracking: (state) => {
      state.locationTracking.isTracking = true;
    },
    
    stopLocationTracking: (state) => {
      state.locationTracking.isTracking = false;
      state.locationTracking.currentLocation = null;
    },
    
    updateCurrentLocation: (state, action: PayloadAction<{ latitude: number; longitude: number }>) => {
      state.locationTracking.currentLocation = action.payload;
    },
    
    removeAcceptedOrder: (state, action: PayloadAction<number>) => {
      state.availableOrders = state.availableOrders.filter(order => order.id !== action.payload);
    },
  },
  extraReducers: (builder) => {
    builder
      // Fetch available orders
      .addCase(fetchAvailableOrders.pending, (state) => {
        state.isLoading = true;
        state.error = null;
      })
      .addCase(fetchAvailableOrders.fulfilled, (state, action) => {
        state.isLoading = false;
        state.availableOrders = action.payload;
      })
      .addCase(fetchAvailableOrders.rejected, (state, action) => {
        state.isLoading = false;
        state.error = action.payload as string;
      })
      
      // Accept order
      .addCase(acceptOrder.pending, (state) => {
        state.isLoading = true;
        state.error = null;
      })
      .addCase(acceptOrder.fulfilled, (state, action) => {
        state.isLoading = false;
        state.myDeliveries.unshift(action.payload);
        // Remove from available orders
        state.availableOrders = state.availableOrders.filter(
          order => order.id !== action.payload.order_id
        );
      })
      .addCase(acceptOrder.rejected, (state, action) => {
        state.isLoading = false;
        state.error = action.payload as string;
      })
      
      // Fetch my deliveries
      .addCase(fetchMyDeliveries.pending, (state) => {
        state.isLoading = true;
        state.error = null;
      })
      .addCase(fetchMyDeliveries.fulfilled, (state, action) => {
        state.isLoading = false;
        state.myDeliveries = action.payload;
      })
      .addCase(fetchMyDeliveries.rejected, (state, action) => {
        state.isLoading = false;
        state.error = action.payload as string;
      })
      
      // Update delivery status
      .addCase(updateDeliveryStatus.fulfilled, (state, action) => {
        const index = state.myDeliveries.findIndex(delivery => delivery.id === action.payload.id);
        if (index >= 0) {
          state.myDeliveries[index] = action.payload;
        }
        if (state.selectedDelivery?.id === action.payload.id) {
          state.selectedDelivery = action.payload;
        }
      })
      
      // Update location
      .addCase(updateLocation.fulfilled, (state, action) => {
        const { id, latitude, longitude } = action.payload;
        const index = state.myDeliveries.findIndex(delivery => delivery.id === id);
        if (index >= 0) {
          state.myDeliveries[index].current_latitude = latitude;
          state.myDeliveries[index].current_longitude = longitude;
        }
        if (state.selectedDelivery?.id === id) {
          state.selectedDelivery.current_latitude = latitude;
          state.selectedDelivery.current_longitude = longitude;
        }
      })
      
      // Complete delivery
      .addCase(completeDelivery.fulfilled, (state, action) => {
        const index = state.myDeliveries.findIndex(delivery => delivery.id === action.payload);
        if (index >= 0) {
          state.myDeliveries[index].status = 'delivered';
          state.myDeliveries[index].delivered_at = new Date().toISOString();
        }
        if (state.selectedDelivery?.id === action.payload) {
          state.selectedDelivery.status = 'delivered';
          state.selectedDelivery.delivered_at = new Date().toISOString();
        }
      });
  },
});

export const {
  clearError,
  setSelectedDelivery,
  startLocationTracking,
  stopLocationTracking,
  updateCurrentLocation,
  removeAcceptedOrder,
} = deliverySlice.actions;

export default deliverySlice.reducer;
