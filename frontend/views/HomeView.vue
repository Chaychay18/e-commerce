<template>
  <div class="home">
    <!-- Hero Section -->
    <section class="hero">
      <div class="hero-content">
        <div class="hero-text">
          <h1 class="hero-title">
            Welcome to <span class="brand">ShopHub</span>
          </h1>
          <p class="hero-subtitle">
            Discover amazing products at unbeatable prices. Your trusted online marketplace for quality shopping.
          </p>
          <div class="hero-buttons">
            <router-link to="/products" class="btn btn-primary btn-lg">
              Shop Now 🛍️
            </router-link>
            <a href="#featured" class="btn btn-outline btn-lg">
              View Deals
            </a>
          </div>
        </div>
        <div class="hero-image">
          <div class="hero-illustration">
            <div class="shopping-bag">🛍️</div>
            <div class="product-icons">
              <span class="product-icon">💻</span>
              <span class="product-icon">👕</span>
              <span class="product-icon">📱</span>
              <span class="product-icon">🎧</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Stats Section -->
    <section class="stats">
      <div class="container">
        <div class="stats-grid">
          <div class="stat-item">
            <div class="stat-number">1000+</div>
            <div class="stat-label">Products</div>
          </div>
          <div class="stat-item">
            <div class="stat-number">50+</div>
            <div class="stat-label">Categories</div>
          </div>
          <div class="stat-item">
            <div class="stat-number">24/7</div>
            <div class="stat-label">Support</div>
          </div>
          <div class="stat-item">
            <div class="stat-number">Free</div>
            <div class="stat-label">Shipping</div>
          </div>
        </div>
      </div>
    </section>

    <!-- Featured Products -->
    <section id="featured" class="featured">
      <div class="container">
        <div class="section-header">
          <h2 class="section-title">
            <span class="title-icon">⭐</span>
            Featured Products
          </h2>
          <p class="section-subtitle">Handpicked products just for you</p>
        </div>

        <div v-if="loading" class="loading-container">
          <div class="loading-spinner"></div>
          <p>Loading amazing products...</p>
        </div>

        <div v-else-if="featuredProducts.length === 0" class="empty-state">
          <div class="empty-icon">📦</div>
          <h3>No featured products available</h3>
          <p>Check back later for our amazing deals!</p>
        </div>

        <div v-else class="products-grid">
          <ProductCard
            v-for="product in featuredProducts"
            :key="product.id"
            :product="product"
          />
        </div>
      </div>
    </section>

    <!-- Categories -->
    <section class="categories">
      <div class="container">
        <div class="section-header">
          <h2 class="section-title">
            <span class="title-icon">🏷️</span>
            Shop by Category
          </h2>
          <p class="section-subtitle">Find what you're looking for</p>
        </div>

        <div class="categories-grid">
          <div class="category-card" v-for="category in categories" :key="category.name">
            <div class="category-icon">{{ category.icon }}</div>
            <h3>{{ category.name }}</h3>
            <p>{{ category.count }} products</p>
            <router-link :to="`/products?category=${category.name}`" class="category-link">
              Shop Now →
            </router-link>
          </div>
        </div>
      </div>
    </section>

    <!-- Benefits Section -->
    <section class="benefits">
      <div class="container">
        <div class="benefits-grid">
          <div class="benefit-item">
            <div class="benefit-icon">🚚</div>
            <h3>Free Shipping</h3>
            <p>Free shipping on all orders over $50</p>
          </div>
          <div class="benefit-item">
            <div class="benefit-icon">🔄</div>
            <h3>Easy Returns</h3>
            <p>30-day return policy on all items</p>
          </div>
          <div class="benefit-item">
            <div class="benefit-icon">🔒</div>
            <h3>Secure Payment</h3>
            <p>100% secure payment processing</p>
          </div>
          <div class="benefit-item">
            <div class="benefit-icon">💬</div>
            <h3>24/7 Support</h3>
            <p>Dedicated customer support</p>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Section -->
    <section class="cta">
      <div class="container">
        <div class="cta-content">
          <h2 class="cta-title">Ready to Start Shopping?</h2>
          <p class="cta-subtitle">Join thousands of satisfied customers today</p>
          <div class="cta-buttons">
            <router-link to="/products" class="btn btn-primary btn-lg">
              Browse Products
            </router-link>
            <router-link to="/register" class="btn btn-outline btn-lg">
              Sign Up
            </router-link>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'
import ProductCard from '../components/ProductCard.vue'

const loading = ref(true)
const featuredProducts = ref([])

const categories = ref([
  { name: 'Electronics', icon: '💻', count: '250+' },
  { name: 'Fashion', icon: '👕', count: '180+' },
  { name: 'Home & Garden', icon: '🏠', count: '120+' },
  { name: 'Sports', icon: '⚽', count: '95+' },
  { name: 'Books', icon: '📚', count: '300+' },
  { name: 'Toys', icon: '🧸', count: '150+' }
])

const loadFeaturedProducts = async () => {
  try {
    const response = await api.getFeaturedProducts({ limit: 8 })
    featuredProducts.value = response.data
  } catch (error) {
    console.error('Error loading featured products:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadFeaturedProducts()
})
</script>

<style scoped>
/* Hero Section */
.hero {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 6rem 0 4rem;
  position: relative;
  overflow: hidden;
}

.hero::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="25" cy="25" r="1" fill="white" opacity="0.1"/><circle cx="75" cy="75" r="1" fill="white" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>');
  opacity: 0.3;
}

.hero-content {
  position: relative;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4rem;
  align-items: center;
  min-height: 400px;
}

.hero-text {
  z-index: 1;
}

.hero-title {
  font-size: 3.5rem;
  font-weight: 800;
  margin-bottom: 1.5rem;
  line-height: 1.2;
  color: white;
}

.brand {
  background: linear-gradient(135deg, #ffd700, #ffed4e);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
}

.hero-subtitle {
  font-size: 1.25rem;
  margin-bottom: 2.5rem;
  opacity: 0.95;
  line-height: 1.6;
  max-width: 500px;
}

.hero-buttons {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.hero-image {
  display: flex;
  justify-content: center;
  align-items: center;
}

.hero-illustration {
  position: relative;
  width: 300px;
  height: 300px;
  animation: float 6s ease-in-out infinite;
}

.shopping-bag {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  font-size: 4rem;
  z-index: 2;
}

.product-icons {
  position: absolute;
  width: 100%;
  height: 100%;
}

.product-icon {
  position: absolute;
  font-size: 2rem;
  animation: floatIcon 3s ease-in-out infinite;
}

.product-icon:nth-child(1) { top: 20%; left: 20%; animation-delay: 0.5s; }
.product-icon:nth-child(2) { top: 30%; right: 25%; animation-delay: 1s; }
.product-icon:nth-child(3) { bottom: 30%; left: 15%; animation-delay: 1.5s; }
.product-icon:nth-child(4) { bottom: 20%; right: 20%; animation-delay: 2s; }

@keyframes float {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-20px); }
}

@keyframes floatIcon {
  0%, 100% { transform: translate(0, 0) rotate(0deg); }
  25% { transform: translate(10px, -5px) rotate(5deg); }
  50% { transform: translate(-5px, -10px) rotate(-5deg); }
  75% { transform: translate(-10px, 5px) rotate(3deg); }
}

/* Stats Section */
.stats {
  background: white;
  padding: 3rem 0;
  border-bottom: 1px solid #e9ecef;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 2rem;
  text-align: center;
}

.stat-item {
  padding: 2rem;
  border-radius: 12px;
  background: #f8f9fa;
  transition: all 0.3s ease;
}

.stat-item:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 25px rgba(0,0,0,0.1);
}

.stat-number {
  font-size: 2.5rem;
  font-weight: 700;
  color: #667eea;
  margin-bottom: 0.5rem;
}

.stat-label {
  color: #6c757d;
  font-weight: 500;
  text-transform: uppercase;
  font-size: 0.875rem;
  letter-spacing: 1px;
}

/* Featured Products */
.featured {
  padding: 4rem 0;
  background: #f8f9fa;
}

.section-header {
  text-align: center;
  margin-bottom: 3rem;
}

.section-title {
  font-size: 2.5rem;
  font-weight: 700;
  color: #2d3748;
  margin-bottom: 0.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.title-icon {
  font-size: 2rem;
}

.section-subtitle {
  color: #6c757d;
  font-size: 1.125rem;
  margin-top: 0.5rem;
}

.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 3rem;
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 4px solid #f3f3f3;
  border-top: 4px solid #667eea;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 1rem;
}

.empty-state {
  text-align: center;
  padding: 3rem;
}

.empty-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.empty-state h3 {
  font-size: 1.5rem;
  color: #4a5568;
  margin-bottom: 0.5rem;
}

.empty-state p {
  color: #6c757d;
}

.products-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 2rem;
}

/* Categories Section */
.categories {
  padding: 4rem 0;
  background: white;
}

.categories-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
}

.category-card {
  background: white;
  padding: 2rem;
  border-radius: 16px;
  text-align: center;
  border: 2px solid #e9ecef;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}

.category-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.category-card:hover {
  transform: translateY(-5px);
  border-color: #667eea;
  box-shadow: 0 10px 25px rgba(102, 126, 234, 0.15);
}

.category-card:hover::before {
  opacity: 1;
}

.category-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.category-card h3 {
  font-size: 1.25rem;
  font-weight: 600;
  color: #2d3748;
  margin-bottom: 0.5rem;
}

.category-card p {
  color: #6c757d;
  margin-bottom: 1.5rem;
}

.category-link {
  display: inline-block;
  color: #667eea;
  text-decoration: none;
  font-weight: 600;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  transition: all 0.3s ease;
}

.category-link:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(102, 126, 234, 0.3);
}

/* Benefits Section */
.benefits {
  background: linear-gradient(135deg, #2d3748 0%, #1a202c 100%);
  padding: 4rem 0;
  color: white;
}

.benefits-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 3rem;
}

.benefit-item {
  text-align: center;
}

.benefit-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
  filter: grayscale(1);
}

.benefit-item h3 {
  font-size: 1.25rem;
  font-weight: 600;
  margin-bottom: 0.5rem;
}

.benefit-item p {
  opacity: 0.8;
  line-height: 1.5;
}

/* CTA Section */
.cta {
  background: white;
  padding: 4rem 0;
  text-align: center;
}

.cta-content {
  max-width: 600px;
  margin: 0 auto;
}

.cta-title {
  font-size: 2.5rem;
  font-weight: 700;
  color: #2d3748;
  margin-bottom: 1rem;
}

.cta-subtitle {
  font-size: 1.125rem;
  color: #6c757d;
  margin-bottom: 2rem;
}

.cta-buttons {
  display: flex;
  gap: 1rem;
  justify-content: center;
  flex-wrap: wrap;
}

/* Responsive Design */
@media (max-width: 768px) {
  .hero-content {
    grid-template-columns: 1fr;
    text-align: center;
    gap: 2rem;
  }

  .hero-title {
    font-size: 2.5rem;
  }

  .hero-buttons {
    justify-content: center;
  }

  .hero-illustration {
    transform: scale(0.8);
  }

  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .section-title {
    font-size: 2rem;
  }

  .categories-grid {
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  }

  .benefits-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 2rem;
  }

  .cta-buttons {
    flex-direction: column;
  }
}

@media (max-width: 480px) {
  .hero-title {
    font-size: 2rem;
  }

  .stats-grid {
    grid-template-columns: 1fr;
  }

  .categories-grid {
    grid-template-columns: 1fr;
  }

  .benefits-grid {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }
}

/* Additional utility classes */
.btn-outline {
  background: transparent;
  color: #667eea;
  border: 2px solid #667eea;
}

.btn-outline:hover {
  background: #667eea;
  color: white;
}
</style>