import { defineStore } from 'pinia';
import api from '../services/api';

export const useUserStore = defineStore('user', {
  state: () => ({
    user: JSON.parse(localStorage.getItem('user') || 'null'),
    token: localStorage.getItem('token') || null,
    isLoading: false,
  }),

  getters: {
    isLoggedIn: (state) => !!state.token && !!state.user,
    isAdmin: (state) => state.user?.is_admin || false,
    currentUser: (state) => state.user,
    userName: (state) => state.user?.full_name || state.user?.username || 'User',
  },

  actions: {
    async login(credentials) {
      this.isLoading = true;
      try {
        const response = await api.login(credentials);
        const { access_token, expires_in } = response.data;

        this.token = access_token;
        localStorage.setItem('token', this.token);

        // Get user info from backend
        await this.fetchCurrentUser();

        return true;
      } catch (error) {
        console.error('Login error:', error);
        this.logout(); // Clean up on failed login
        throw error;
      } finally {
        this.isLoading = false;
      }
    },

    async register(userData) {
      this.isLoading = true;
      try {
        const response = await api.register(userData);
        return response.data;
      } catch (error) {
        console.error('Registration error:', error);
        throw error;
      } finally {
        this.isLoading = false;
      }
    },

    async fetchCurrentUser() {
      try {
        const response = await api.getCurrentUser();
        this.user = response.data;
        localStorage.setItem('user', JSON.stringify(this.user));
        return this.user;
      } catch (error) {
        console.error('Failed to fetch user:', error);
        this.logout(); // Clean up if we can't get user info
        throw error;
      }
    },

    async logout() {
      try {
        await api.logout();
      } catch (error) {
        console.error('Logout error:', error);
      } finally {
        this.user = null;
        this.token = null;
        localStorage.removeItem('token');
        localStorage.removeItem('user');
      }
    },

    // Initialize user from stored token on app start
    async initializeAuth() {
      if (this.token && !this.user) {
        try {
          await this.fetchCurrentUser();
        } catch (error) {
          this.logout(); // Clean up if token is invalid
        }
      }
    },
  },
});