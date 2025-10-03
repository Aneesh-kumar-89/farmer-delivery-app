import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit';
import { productsAPI } from '../../services/api';

export interface Product {
  id: number;
  name: string;
  description?: string;
  price_per_unit: number;
  unit: string;
  quantity_available: number;
  minimum_order_quantity: number;
  farmer_id: number;
  category_id: number;
  image_urls?: string;
  is_organic: boolean;
  harvest_date?: string;
  expiry_date?: string;
  is_available: boolean;
  is_featured: boolean;
  created_at: string;
  updated_at?: string;
  farmer?: any;
  category?: any;
}

export interface ProductCategory {
  id: number;
  name: string;
  description?: string;
  image_url?: string;
  is_active: boolean;
  created_at: string;
}

interface ProductState {
  products: Product[];
  featuredProducts: Product[];
  categories: ProductCategory[];
  selectedProduct: Product | null;
  isLoading: boolean;
  error: string | null;
  filters: {
    category_id?: number;
    search?: string;
    min_price?: number;
    max_price?: number;
    is_organic?: boolean;
    city?: string;
  };
  pagination: {
    page: number;
    limit: number;
    total: number;
    hasMore: boolean;
  };
}

const initialState: ProductState = {
  products: [],
  featuredProducts: [],
  categories: [],
  selectedProduct: null,
  isLoading: false,
  error: null,
  filters: {},
  pagination: {
    page: 0,
    limit: 20,
    total: 0,
    hasMore: true,
  },
};

// Async thunks
export const fetchProducts = createAsyncThunk(
  'products/fetchProducts',
  async (params: { page?: number; filters?: any; token: string }, { rejectWithValue }) => {
    try {
      const { page = 0, filters = {}, token } = params;
      const response = await productsAPI.getProducts(
        { skip: page * 20, limit: 20, ...filters },
        token
      );
      return { products: response, page, filters };
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch products');
    }
  }
);

export const fetchFeaturedProducts = createAsyncThunk(
  'products/fetchFeaturedProducts',
  async (token: string, { rejectWithValue }) => {
    try {
      const response = await productsAPI.getFeaturedProducts(token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch featured products');
    }
  }
);

export const fetchProductById = createAsyncThunk(
  'products/fetchProductById',
  async ({ id, token }: { id: number; token: string }, { rejectWithValue }) => {
    try {
      const response = await productsAPI.getProductById(id, token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch product');
    }
  }
);

export const fetchCategories = createAsyncThunk(
  'products/fetchCategories',
  async (token: string, { rejectWithValue }) => {
    try {
      const response = await productsAPI.getCategories(token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch categories');
    }
  }
);

export const searchProducts = createAsyncThunk(
  'products/searchProducts',
  async ({ query, token }: { query: string; token: string }, { rejectWithValue }) => {
    try {
      const response = await productsAPI.searchProducts(query, token);
      return response;
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to search products');
    }
  }
);

const productSlice = createSlice({
  name: 'products',
  initialState,
  reducers: {
    clearError: (state) => {
      state.error = null;
    },
    setFilters: (state, action: PayloadAction<any>) => {
      state.filters = { ...state.filters, ...action.payload };
      state.pagination.page = 0;
      state.pagination.hasMore = true;
    },
    clearFilters: (state) => {
      state.filters = {};
      state.pagination.page = 0;
      state.pagination.hasMore = true;
    },
    setSelectedProduct: (state, action: PayloadAction<Product | null>) => {
      state.selectedProduct = action.payload;
    },
    resetProducts: (state) => {
      state.products = [];
      state.pagination.page = 0;
      state.pagination.hasMore = true;
    },
  },
  extraReducers: (builder) => {
    builder
      // Fetch products
      .addCase(fetchProducts.pending, (state) => {
        state.isLoading = true;
        state.error = null;
      })
      .addCase(fetchProducts.fulfilled, (state, action) => {
        state.isLoading = false;
        const { products, page, filters } = action.payload;
        
        if (page === 0) {
          state.products = products;
        } else {
          state.products = [...state.products, ...products];
        }
        
        state.pagination.page = page;
        state.pagination.hasMore = products.length === state.pagination.limit;
        state.filters = filters;
      })
      .addCase(fetchProducts.rejected, (state, action) => {
        state.isLoading = false;
        state.error = action.payload as string;
      })
      
      // Fetch featured products
      .addCase(fetchFeaturedProducts.fulfilled, (state, action) => {
        state.featuredProducts = action.payload;
      })
      
      // Fetch product by ID
      .addCase(fetchProductById.pending, (state) => {
        state.isLoading = true;
        state.error = null;
      })
      .addCase(fetchProductById.fulfilled, (state, action) => {
        state.isLoading = false;
        state.selectedProduct = action.payload;
      })
      .addCase(fetchProductById.rejected, (state, action) => {
        state.isLoading = false;
        state.error = action.payload as string;
      })
      
      // Fetch categories
      .addCase(fetchCategories.fulfilled, (state, action) => {
        state.categories = action.payload;
      })
      
      // Search products
      .addCase(searchProducts.pending, (state) => {
        state.isLoading = true;
        state.error = null;
      })
      .addCase(searchProducts.fulfilled, (state, action) => {
        state.isLoading = false;
        state.products = action.payload;
        state.pagination.page = 0;
        state.pagination.hasMore = false;
      })
      .addCase(searchProducts.rejected, (state, action) => {
        state.isLoading = false;
        state.error = action.payload as string;
      });
  },
});

export const {
  clearError,
  setFilters,
  clearFilters,
  setSelectedProduct,
  resetProducts,
} = productSlice.actions;

export default productSlice.reducer;
