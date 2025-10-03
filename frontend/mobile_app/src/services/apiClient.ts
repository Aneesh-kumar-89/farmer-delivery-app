import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

// Your working backend API
const API_BASE_URL = 'http://localhost:8002/api/v1';

class ApiClient {
  private axiosInstance;

  constructor() {
    this.axiosInstance = axios.create({
      baseURL: API_BASE_URL,
      timeout: 10000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Request interceptor to add auth token
    this.axiosInstance.interceptors.request.use(
      async (config) => {
        const token = await AsyncStorage.getItem('access_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Response interceptor for error handling
    this.axiosInstance.interceptors.response.use(
      (response) => response,
      async (error) => {
        if (error.response?.status === 401) {
          // Token expired, clear storage and redirect to login
          await AsyncStorage.multiRemove(['access_token', 'user_data']);
          // You can dispatch a logout action here
        }
        return Promise.reject(error);
      }
    );
  }

  // Authentication
  async login(email: string, password: string) {
    const response = await this.axiosInstance.post('/auth/login', {
      email,
      password,
    });
    
    if (response.data.access_token) {
      await AsyncStorage.setItem('access_token', response.data.access_token);
    }
    
    return response.data;
  }

  async register(userData: any) {
    const response = await this.axiosInstance.post('/auth/register', userData);
    return response.data;
  }

  async getCurrentUser() {
    const response = await this.axiosInstance.get('/auth/me');
    await AsyncStorage.setItem('user_data', JSON.stringify(response.data));
    return response.data;
  }

  async logout() {
    await AsyncStorage.multiRemove(['access_token', 'user_data']);
  }

  // Products
  async getProducts(params?: any) {
    const response = await this.axiosInstance.get('/products', { params });
    return response.data;
  }

  async getProductById(id: number) {
    const response = await this.axiosInstance.get(`/products/${id}`);
    return response.data;
  }

  async createProduct(productData: any) {
    const response = await this.axiosInstance.post('/products', productData);
    return response.data;
  }

  async getCategories() {
    const response = await this.axiosInstance.get('/categories');
    return response.data;
  }

  // Orders
  async createOrder(orderData: any) {
    const response = await this.axiosInstance.post('/orders', orderData);
    return response.data;
  }

  async getOrders(params?: any) {
    const response = await this.axiosInstance.get('/orders', { params });
    return response.data;
  }

  async getOrderById(id: number) {
    const response = await this.axiosInstance.get(`/orders/${id}`);
    return response.data;
  }

  // Dashboard
  async getDashboardStats() {
    const response = await this.axiosInstance.get('/dashboard/stats');
    return response.data;
  }

  // Health check
  async healthCheck() {
    const response = await axios.get('http://localhost:8002/health');
    return response.data;
  }
}

export const apiClient = new ApiClient();
export default apiClient;
