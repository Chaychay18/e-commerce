<template>
  <div id="app">
    <!-- Header Navigation -->
    <header class="header">
      <div class="container">
        <div class="header-left">
          <router-link to="/" class="logo">
            <span class="logo-icon">🛍️</span>
            <span class="logo-text">ShopHub</span>
          </router-link>
        </div>

        <div class="header-center">
          <div class="search-bar">
            <input
              type="text"
              placeholder="Search products..."
              v-model="searchQuery"
              @keyup.enter="handleSearch"
              class="search-input"
            >
            <button @click="handleSearch" class="search-btn">
              🔍
            </button>
          </div>
        </div>

        <div class="header-right">
          <div class="nav-links">
            <router-link to="/" class="nav-link">Home</router-link>
            <router-link to="/products" class="nav-link">Shop</router-link>

            <template v-if="isLoggedIn">
              <div class="user-dropdown" @click="toggleUserMenu">
                <span class="user-avatar">👤</span>
                <span class="user-name">{{ userName }}</span>
                <div class="dropdown-menu" v-if="showUserMenu">
                  <router-link to="/profile" class="dropdown-item">Profile</router-link>
                  <router-link to="/orders" class="dropdown-item">My Orders</router-link>
                  <button @click="handleLogout" class="dropdown-item logout-btn">Logout</button>
                </div>
              </div>

              <router-link to="/cart" class="cart-link">
                <span class="cart-icon">🛒</span>
                <span class="cart-count" v-if="totalItems > 0">{{ totalItems }}</span>
              </router-link>
            </template>
            <template v-else>
              <router-link to="/login" class="auth-link">Login</router-link>
              <router-link to="/register" class="auth-link register-btn">Sign Up</router-link>
            </template>
          </div>
        </div>
      </div>
    </header>

    <!-- Main Content -->
    <main class="main-content">
      <div class="container">
        <router-view />
      </div>
    </main>

    <!-- Footer -->
    <footer class="footer">
      <div class="container">
        <div class="footer-content">
          <div class="footer-section">
            <h4>ShopHub</h4>
            <p>Your trusted online marketplace for quality products at great prices.</p>
            <div class="social-links">
              <a href="#" class="social-link">📘</a>
              <a href="#" class="social-link">📧</a>
              <a href="#" class="social-link">📱</a>
            </div>
          </div>

          <div class="footer-section">
            <h4>Quick Links</h4>
            <router-link to="/" class="footer-link">Home</router-link>
            <router-link to="/products" class="footer-link">All Products</router-link>
            <router-link to="/about" class="footer-link">About Us</router-link>
            <router-link to="/contact" class="footer-link">Contact</router-link>
          </div>

          <div class="footer-section">
            <h4>Customer Service</h4>
            <router-link to="/help" class="footer-link">Help Center</router-link>
            <router-link to="/shipping" class="footer-link">Shipping Info</router-link>
            <router-link to="/returns" class="footer-link">Returns</router-link>
            <router-link to="/faq" class="footer-link">FAQ</router-link>
          </div>

          <div class="footer-section">
            <h4>Newsletter</h4>
            <p>Subscribe to get special offers and updates</p>
            <div class="newsletter-form">
              <input type="email" placeholder="Your email" class="newsletter-input">
              <button class="newsletter-btn">Subscribe</button>
            </div>
          </div>
        </div>

        <div class="footer-bottom">
          <p>&copy; 2024 ShopHub. All rights reserved.</p>
          <div class="footer-bottom-links">
            <a href="#">Privacy Policy</a>
            <a href="#">Terms of Service</a>
            <a href="#">Cookie Policy</a>
          </div>
        </div>
      </div>
    </footer>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { useUserStore } from './stores/user';
import { useCartStore } from './stores/cart';

export default {
  name: 'App',
  setup() {
    const router = useRouter();
    const userStore = useUserStore();
    const cartStore = useCartStore();

    const searchQuery = ref('');
    const showUserMenu = ref(false);

    const isLoggedIn = computed(() => userStore.isLoggedIn);
    const userName = computed(() => userStore.userName);
    const totalItems = computed(() => cartStore.totalItems);

    const handleLogout = async () => {
      showUserMenu.value = false;
      await userStore.logout();
      cartStore.clearCart();
      router.push('/');
    };

    const handleSearch = () => {
      if (searchQuery.value.trim()) {
        router.push({
          path: '/products',
          query: { search: searchQuery.value.trim() }
        });
        searchQuery.value = '';
      }
    };

    const toggleUserMenu = () => {
      showUserMenu.value = !showUserMenu.value;
    };

    // Close dropdown when clicking outside
    const handleClickOutside = (event) => {
      if (!event.target.closest('.user-dropdown')) {
        showUserMenu.value = false;
      }
    };

    onMounted(() => {
      document.addEventListener('click', handleClickOutside);
      // Initialize authentication state
      userStore.initializeAuth();
    });

    return {
      searchQuery,
      showUserMenu,
      isLoggedIn,
      userName,
      totalItems,
      handleLogout,
      handleSearch,
      toggleUserMenu,
    };
  },
};
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
  line-height: 1.6;
  color: #333;
  background: #f8f9fa;
}

#app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 24px;
}

/* Header Styles */
.header {
  background: white;
  border-bottom: 1px solid #e9ecef;
  box-shadow: 0 2px 4px rgba(0,0,0,0.08);
  position: sticky;
  top: 0;
  z-index: 1000;
}

.header .container {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem 0;
}

.header-left {
  flex: 0 0 auto;
}

.logo {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 1.5rem;
  font-weight: 700;
  color: #2d3748;
  text-decoration: none;
  transition: color 0.2s;
}

.logo:hover {
  color: #4a5568;
}

.logo-icon {
  font-size: 1.8rem;
}

.logo-text {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.header-center {
  flex: 1;
  max-width: 600px;
  margin: 0 2rem;
}

.search-bar {
  display: flex;
  align-items: center;
  background: #f7fafc;
  border: 2px solid #e2e8f0;
  border-radius: 50px;
  overflow: hidden;
  transition: all 0.2s;
}

.search-bar:focus-within {
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.search-input {
  flex: 1;
  padding: 0.75rem 1rem;
  border: none;
  background: transparent;
  font-size: 0.95rem;
  outline: none;
}

.search-input::placeholder {
  color: #a0aec0;
}

.search-btn {
  background: transparent;
  border: none;
  padding: 0.75rem 1rem;
  cursor: pointer;
  font-size: 1.2rem;
  transition: transform 0.2s;
}

.search-btn:hover {
  transform: scale(1.1);
}

.header-right {
  flex: 0 0 auto;
}

.nav-links {
  display: flex;
  align-items: center;
  gap: 2rem;
}

.nav-link {
  color: #4a5568;
  text-decoration: none;
  font-weight: 500;
  padding: 0.5rem 0;
  border-bottom: 2px solid transparent;
  transition: all 0.2s;
}

.nav-link:hover,
.nav-link.router-link-active {
  color: #667eea;
  border-bottom-color: #667eea;
}

.user-dropdown {
  position: relative;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  cursor: pointer;
  padding: 0.5rem;
  border-radius: 8px;
  transition: background 0.2s;
}

.user-dropdown:hover {
  background: #f7fafc;
}

.user-avatar {
  font-size: 1.5rem;
  background: #e2e8f0;
  border-radius: 50%;
  width: 36px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.user-name {
  font-weight: 500;
  color: #2d3748;
}

.dropdown-menu {
  position: absolute;
  top: 100%;
  right: 0;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0,0,0,0.1);
  min-width: 200px;
  margin-top: 0.5rem;
  z-index: 1001;
}

.dropdown-item {
  display: block;
  padding: 0.75rem 1rem;
  color: #4a5568;
  text-decoration: none;
  font-weight: 500;
  transition: background 0.2s;
  border: none;
  background: none;
  width: 100%;
  text-align: left;
  cursor: pointer;
}

.dropdown-item:hover {
  background: #f7fafc;
}

.dropdown-item:first-child {
  border-radius: 8px 8px 0 0;
}

.dropdown-item:last-child {
  border-radius: 0 0 8px 8px;
}

.logout-btn {
  color: #e53e3e;
}

.cart-link {
  position: relative;
  color: #4a5568;
  text-decoration: none;
  padding: 0.5rem;
  border-radius: 8px;
  transition: all 0.2s;
}

.cart-link:hover {
  background: #f7fafc;
}

.cart-icon {
  font-size: 1.5rem;
}

.cart-count {
  position: absolute;
  top: -2px;
  right: -2px;
  background: #f56565;
  color: white;
  font-size: 0.75rem;
  font-weight: 600;
  min-width: 20px;
  height: 20px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 2px solid white;
}

.auth-link {
  color: #4a5568;
  text-decoration: none;
  font-weight: 500;
  padding: 0.75rem 1.5rem;
  border-radius: 6px;
  transition: all 0.2s;
}

.auth-link:hover {
  background: #f7fafc;
  color: #2d3748;
}

.register-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.register-btn:hover {
  background: linear-gradient(135deg, #5a67d8 0%, #6b42a0 100%);
  transform: translateY(-1px);
}

/* Main Content */
.main-content {
  flex: 1;
  padding: 2rem 0 4rem;
}

/* Footer Styles */
.footer {
  background: #1a202c;
  color: #a0aec0;
  padding: 3rem 0 1rem;
}

.footer-content {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1.5fr;
  gap: 3rem;
  margin-bottom: 2rem;
}

.footer-section h4 {
  color: #f7fafc;
  font-size: 1.1rem;
  font-weight: 600;
  margin-bottom: 1rem;
}

.footer-section p {
  color: #cbd5e0;
  line-height: 1.6;
  margin-bottom: 1rem;
}

.footer-link {
  display: block;
  color: #a0aec0;
  text-decoration: none;
  padding: 0.25rem 0;
  transition: color 0.2s;
}

.footer-link:hover {
  color: #f7fafc;
}

.social-links {
  display: flex;
  gap: 1rem;
}

.social-link {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  background: #2d3748;
  border-radius: 50%;
  color: #a0aec0;
  text-decoration: none;
  transition: all 0.2s;
}

.social-link:hover {
  background: #4a5568;
  color: #f7fafc;
  transform: translateY(-2px);
}

.newsletter-form {
  display: flex;
  gap: 0.5rem;
}

.newsletter-input {
  flex: 1;
  padding: 0.75rem;
  border: 1px solid #4a5568;
  border-radius: 6px;
  background: #2d3748;
  color: #f7fafc;
}

.newsletter-btn {
  padding: 0.75rem 1.5rem;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 500;
  transition: all 0.2s;
}

.newsletter-btn:hover {
  background: #5a67d8;
}

.footer-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 1.5rem;
  border-top: 1px solid #4a5568;
  font-size: 0.9rem;
}

.footer-bottom-links {
  display: flex;
  gap: 2rem;
}

.footer-bottom-links a {
  color: #a0aec0;
  text-decoration: none;
  transition: color 0.2s;
}

.footer-bottom-links a:hover {
  color: #f7fafc;
}

/* Responsive Design */
@media (max-width: 768px) {
  .header .container {
    flex-direction: column;
    gap: 1rem;
  }

  .header-center {
    margin: 0;
    max-width: 100%;
  }

  .nav-links {
    gap: 1rem;
  }

  .footer-content {
    grid-template-columns: 1fr;
    gap: 2rem;
  }

  .footer-bottom {
    flex-direction: column;
    gap: 1rem;
    text-align: center;
  }

  .footer-bottom-links {
    justify-content: center;
  }

  .container {
    padding: 0 16px;
  }
}

/* Common Button Styles */
.btn {
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 500;
  transition: all 0.2s;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.btn-primary:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
}

.btn-secondary {
  background: #6c757d;
  color: white;
}

.btn-danger {
  background: #dc3545;
  color: white;
}

/* Form Styles */
.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 500;
  color: #2d3748;
}

.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  font-size: 1rem;
  transition: all 0.2s;
}

.form-group input:focus,
.form-group textarea:focus,
.form-group select:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

/* Loading Spinner */
.loading {
  display: inline-block;
  width: 20px;
  height: 20px;
  border: 3px solid #f3f3f3;
  border-top: 3px solid #667eea;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
</style>