import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api/v1';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    // Token will be added by individual API calls when needed
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Handle unauthorized access
      // Could dispatch logout action here
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  login: async (credentials: { email: string; password: string }) => {
    const response = await api.post('/auth/login', credentials);
    return response.data;
  },

  register: async (userData: any) => {
    const response = await api.post('/auth/register', userData);
    return response.data;
  },

  refreshToken: async (refreshToken: string) => {
    const response = await api.post('/auth/refresh', {}, {
      headers: { Authorization: `Bearer ${refreshToken}` }
    });
    return response.data;
  },

  getCurrentUser: async (token: string) => {
    const response = await api.get('/auth/me', {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },

  updateProfile: async (profileData: any, token: string) => {
    const response = await api.put('/auth/profile', profileData, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },
};

// Products API
export const productsAPI = {
  getProducts: async (params?: any, token?: string) => {
    const config = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const response = await api.get('/customers/products', { ...config, params });
    return response.data;
  },

  getProductById: async (id: number, token?: string) => {
    const config = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const response = await api.get(`/customers/products/${id}`, config);
    return response.data;
  },

  getFeaturedProducts: async (token?: string) => {
    const config = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const response = await api.get('/customers/featured-products', config);
    return response.data;
  },

  getCategories: async (token?: string) => {
    const config = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const response = await api.get('/customers/categories', config);
    return response.data;
  },

  searchProducts: async (query: string, token?: string) => {
    const config = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const response = await api.get('/customers/search', { ...config, params: { q: query } });
    return response.data;
  },
};

// Orders API
export const ordersAPI = {
  createOrder: async (orderData: any, token: string) => {
    const response = await api.post('/customers/orders', orderData, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },

  getOrders: async (params?: any, token?: string) => {
    const config = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const response = await api.get('/customers/orders', { ...config, params });
    return response.data;
  },

  getOrderById: async (id: number, token: string) => {
    const response = await api.get(`/customers/orders/${id}`, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },

  updateOrder: async (id: number, orderData: any, token: string) => {
    const response = await api.patch(`/customers/orders/${id}`, orderData, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },

  cancelOrder: async (id: number, token: string) => {
    const response = await api.delete(`/customers/orders/${id}`, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },
};

// Farmer API
export const farmerAPI = {
  getProducts: async (params?: any, token?: string) => {
    const config = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const response = await api.get('/farmers/products', { ...config, params });
    return response.data;
  },

  createProduct: async (productData: any, token: string) => {
    const response = await api.post('/farmers/products', productData, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },

  updateProduct: async (id: number, productData: any, token: string) => {
    const response = await api.put(`/farmers/products/${id}`, productData, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },

  deleteProduct: async (id: number, token: string) => {
    const response = await api.delete(`/farmers/products/${id}`, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },

  getOrders: async (params?: any, token?: string) => {
    const config = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const response = await api.get('/farmers/orders', { ...config, params });
    return response.data;
  },

  updateOrderStatus: async (id: number, status: string, token: string) => {
    const response = await api.patch(`/farmers/orders/${id}/status`, { status }, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },

  getDashboardStats: async (token: string) => {
    const response = await api.get('/farmers/dashboard/stats', {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },
};

// Delivery API
export const deliveryAPI = {
  getAvailableOrders: async (params?: any, token?: string) => {
    const config = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const response = await api.get('/delivery/available-orders', { ...config, params });
    return response.data;
  },

  acceptOrder: async (orderId: number, token: string) => {
    const response = await api.post(`/delivery/accept-order/${orderId}`, {}, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },

  getMyDeliveries: async (params?: any, token?: string) => {
    const config = token ? { headers: { Authorization: `Bearer ${token}` } } : {};
    const response = await api.get('/delivery/my-deliveries', { ...config, params });
    return response.data;
  },

  updateDeliveryStatus: async (id: number, deliveryData: any, token: string) => {
    const response = await api.patch(`/delivery/deliveries/${id}`, deliveryData, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },

  updateLocation: async (id: number, latitude: string, longitude: string, token: string) => {
    const response = await api.post(`/delivery/deliveries/${id}/location`, 
      { latitude, longitude }, 
      { headers: { Authorization: `Bearer ${token}` } }
    );
    return response.data;
  },

  completeDelivery: async (id: number, token: string) => {
    const response = await api.post(`/delivery/deliveries/${id}/complete`, {}, {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },

  getDashboardStats: async (token: string) => {
    const response = await api.get('/delivery/dashboard/stats', {
      headers: { Authorization: `Bearer ${token}` }
    });
    return response.data;
  },
};

export default api;
