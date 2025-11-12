import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8001/api',  // Updated to match backend port
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests if available
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle errors globally
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export default {
  // Products
  getProducts(params = {}) {
    return api.get('/products', { params });
  },
  getProduct(id) {
    return api.get(`/products/${id}`);
  },
  createProduct(productData) {
    return api.post('/products', productData);
  },
  updateProduct(id, productData) {
    return api.put(`/products/${id}`, productData);
  },
  deleteProduct(id) {
    return api.delete(`/products/${id}`);
  },
  getCategories() {
    return api.get('/products/categories/');
  },
  getFeaturedProducts(params = {}) {
    return api.get('/products/featured/', { params });
  },

  // Auth
  login(credentials) {
    return api.post('/auth/login', credentials);
  },
  register(userData) {
    return api.post('/auth/register', userData);
  },
  getCurrentUser() {
    return api.get('/auth/me');
  },
  logout() {
    return api.post('/auth/logout');
  },

  // User Profile
  getUserProfile() {
    return api.get('/users/profile');
  },
  updateUserProfile(userData) {
    return api.put('/users/profile', userData);
  },

  // Orders
  createOrder(orderData) {
    return api.post('/orders', orderData);
  },
  getOrders() {
    return api.get('/orders');
  },
  getOrder(id) {
    return api.get(`/orders/${id}`);
  },

  // Cart
  getCart() {
    return api.get('/cart/');
  },
  addToCart(itemData) {
    return api.post('/cart/', itemData);
  },
  updateCartItem(itemId, itemData) {
    return api.put(`/cart/${itemId}`, itemData);
  },
  removeFromCart(itemId) {
    return api.delete(`/cart/${itemId}`);
  },
};