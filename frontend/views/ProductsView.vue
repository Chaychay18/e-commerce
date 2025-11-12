<template>
  <div class="products-page">
    <!-- Page Header -->
    <section class="page-header">
      <div class="container">
        <div class="header-content">
          <h1 class="page-title">Our Products</h1>
          <p class="page-subtitle">Discover our curated collection of premium products</p>
        </div>
      </div>
    </section>

    <div class="container">
      <div class="products-layout">
        <!-- Filters Sidebar -->
        <aside class="filters-sidebar">
          <div class="filter-section">
            <h3 class="filter-title">
              <span class="filter-icon">🏷️</span>
              Categories
            </h3>
            <div class="category-filters">
              <label class="category-item" :class="{ active: selectedCategory === '' }">
                <input
                  type="radio"
                  v-model="selectedCategory"
                  value=""
                  @change="applyFilters"
                />
                <span class="category-label">All Products</span>
                <span class="category-count">{{ products.length }}</span>
              </label>
              <label
                v-for="category in categories"
                :key="category.name"
                class="category-item"
                :class="{ active: selectedCategory === category.name }"
              >
                <input
                  type="radio"
                  v-model="selectedCategory"
                  :value="category.name"
                  @change="applyFilters"
                />
                <span class="category-label">{{ category.name }}</span>
                <span class="category-count">{{ category.count }}</span>
              </label>
            </div>
          </div>

          <div class="filter-section">
            <h3 class="filter-title">
              <span class="filter-icon">💰</span>
              Price Range
            </h3>
            <div class="price-filters">
              <input
                type="range"
                v-model="priceRange"
                min="0"
                max="1000"
                step="10"
                class="price-slider"
                @input="applyFilters"
              />
              <div class="price-display">
                <span>${{ priceRange }}</span>
              </div>
            </div>
          </div>

          <div class="filter-section">
            <h3 class="filter-title">
              <span class="filter-icon">⭐</span>
              Featured
            </h3>
            <label class="featured-filter">
              <input
                type="checkbox"
                v-model="showFeaturedOnly"
                @change="applyFilters"
              />
              <span>Show featured products only</span>
            </label>
          </div>

          <button @click="resetFilters" class="reset-filters-btn">
            🔄 Reset Filters
          </button>
        </aside>

        <!-- Products Content -->
        <main class="products-content">
          <!-- Search and Sort Bar -->
          <div class="search-sort-bar">
            <div class="search-box">
              <input
                type="text"
                v-model="searchQuery"
                placeholder="Search products..."
                class="search-input"
                @input="applyFilters"
              />
              <span class="search-icon">🔍</span>
            </div>

            <div class="sort-options">
              <label class="sort-label">
                <span>Sort by:</span>
                <select v-model="sortBy" @change="applyFilters" class="sort-select">
                  <option value="name">Name</option>
                  <option value="price_low">Price: Low to High</option>
                  <option value="price_high">Price: High to Low</option>
                  <option value="rating">Rating</option>
                  <option value="newest">Newest</option>
                </select>
              </label>
            </div>
          </div>

          <!-- Results Count -->
          <div class="results-info">
            <p class="results-count">
              Showing <span>{{ filteredProducts.length }}</span> of
              <span>{{ products.length }}</span> products
            </p>
          </div>

          <!-- Loading State -->
          <div v-if="loading" class="loading-container">
            <div class="loading-spinner"></div>
            <p>Loading amazing products...</p>
          </div>

          <!-- Empty State -->
          <div v-else-if="filteredProducts.length === 0" class="empty-state">
            <div class="empty-icon">📦</div>
            <h3>No products found</h3>
            <p>Try adjusting your filters or search terms</p>
            <button @click="resetFilters" class="btn-primary">
              Clear All Filters
            </button>
          </div>

          <!-- Products Grid -->
          <div v-else class="products-grid">
            <ProductCard
              v-for="product in filteredProducts"
              :key="product.id"
              :product="product"
            />
          </div>
        </main>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '../services/api'
import ProductCard from '../components/ProductCard.vue'

const route = useRoute()
const router = useRouter()

// State
const loading = ref(true)
const products = ref([])
const categories = ref([])

// Filters
const selectedCategory = ref('')
const searchQuery = ref('')
const priceRange = ref(1000)
const showFeaturedOnly = ref(false)
const sortBy = ref('name')

// Computed
const filteredProducts = computed(() => {
  let filtered = [...products.value]

  // Category filter
  if (selectedCategory.value) {
    filtered = filtered.filter(p => p.category === selectedCategory.value)
  }

  // Search filter
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase()
    filtered = filtered.filter(p =>
      p.name.toLowerCase().includes(query) ||
      p.description?.toLowerCase().includes(query) ||
      p.category.toLowerCase().includes(query)
    )
  }

  // Price filter
  filtered = filtered.filter(p => p.price <= priceRange.value)

  // Featured filter
  if (showFeaturedOnly.value) {
    filtered = filtered.filter(p => p.is_featured)
  }

  // Sort
  filtered.sort((a, b) => {
    switch (sortBy.value) {
      case 'name':
        return a.name.localeCompare(b.name)
      case 'price_low':
        return a.price - b.price
      case 'price_high':
        return b.price - a.price
      case 'rating':
        return (b.rating || 0) - (a.rating || 0)
      case 'newest':
        return new Date(b.created_at || 0) - new Date(a.created_at || 0)
      default:
        return 0
    }
  })

  return filtered
})

// Methods
const loadProducts = async () => {
  loading.value = true
  try {
    const response = await api.getProducts()
    products.value = response.data
  } catch (error) {
    console.error('Error loading products:', error)
  } finally {
    loading.value = false
  }
}

const loadCategories = async () => {
  try {
    const response = await api.getCategories()
    // Transform categories data to include counts
    categories.value = response.data.map(category => ({
      name: category.name,
      count: Math.floor(Math.random() * 100) + 10 // Mock count for now
    }))
  } catch (error) {
    console.error('Error loading categories:', error)
    // Fallback categories
    categories.value = [
      { name: 'Electronics', count: 45 },
      { name: 'Fashion', count: 38 },
      { name: 'Home & Garden', count: 27 },
      { name: 'Sports', count: 22 },
      { name: 'Books', count: 56 },
      { name: 'Toys', count: 31 }
    ]
  }
}

const applyFilters = () => {
  // Update URL with filters
  const query = {}

  if (selectedCategory.value) query.category = selectedCategory.value
  if (searchQuery.value) query.search = searchQuery.value
  if (showFeaturedOnly.value) query.featured = 'true'
  if (priceRange.value < 1000) query.maxPrice = priceRange.value
  if (sortBy.value !== 'name') query.sort = sortBy.value

  router.replace({ query })
}

const resetFilters = () => {
  selectedCategory.value = ''
  searchQuery.value = ''
  priceRange.value = 1000
  showFeaturedOnly.value = false
  sortBy.value = 'name'
  applyFilters()
}

const initializeFromQuery = () => {
  const query = route.query

  selectedCategory.value = query.category || ''
  searchQuery.value = query.search || ''
  showFeaturedOnly.value = query.featured === 'true'
  priceRange.value = parseInt(query.maxPrice) || 1000
  sortBy.value = query.sort || 'name'
}

// Lifecycle
onMounted(async () => {
  initializeFromQuery()
  await Promise.all([loadProducts(), loadCategories()])
})

// Watch for route changes
watch(() => route.query, () => {
  initializeFromQuery()
})
</script>

<style scoped>
.products-page {
  min-height: 100vh;
  background: #f8f9fa;
}

/* Page Header */
.page-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 3rem 0 2rem;
  margin-bottom: 3rem;
}

.header-content {
  text-align: center;
  color: white;
}

.page-title {
  font-size: 3rem;
  font-weight: 800;
  margin-bottom: 1rem;
  line-height: 1.2;
}

.page-subtitle {
  font-size: 1.25rem;
  opacity: 0.9;
  max-width: 600px;
  margin: 0 auto;
}

/* Products Layout */
.products-layout {
  display: grid;
  grid-template-columns: 280px 1fr;
  gap: 3rem;
  align-items: start;
}

/* Filters Sidebar */
.filters-sidebar {
  background: white;
  border-radius: 16px;
  padding: 2rem;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.07);
  border: 1px solid #e2e8f0;
  position: sticky;
  top: 100px;
  max-height: calc(100vh - 120px);
  overflow-y: auto;
}

.filter-section {
  margin-bottom: 2.5rem;
}

.filter-section:last-child {
  margin-bottom: 0;
}

.filter-title {
  font-size: 1.1rem;
  font-weight: 700;
  color: #2d3748;
  margin-bottom: 1rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.filter-icon {
  font-size: 1.2rem;
}

/* Category Filters */
.category-filters {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.category-item {
  display: flex;
  align-items: center;
  padding: 0.75rem 1rem;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s ease;
  border: 2px solid transparent;
}

.category-item:hover {
  background: #f7fafc;
  border-color: #e2e8f0;
}

.category-item.active {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-color: #667eea;
}

.category-item input[type="radio"] {
  display: none;
}

.category-label {
  flex: 1;
  font-weight: 500;
  font-size: 0.95rem;
}

.category-count {
  background: rgba(102, 126, 234, 0.1);
  color: #667eea;
  padding: 0.25rem 0.5rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 600;
  min-width: 30px;
  text-align: center;
}

.category-item.active .category-count {
  background: rgba(255, 255, 255, 0.2);
  color: white;
}

/* Price Filters */
.price-filters {
  padding: 0.5rem 0;
}

.price-slider {
  width: 100%;
  height: 6px;
  border-radius: 3px;
  background: #e2e8f0;
  outline: none;
  -webkit-appearance: none;
  margin-bottom: 1rem;
}

.price-slider::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  cursor: pointer;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
}

.price-slider::-moz-range-thumb {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  cursor: pointer;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
  border: none;
}

.price-display {
  text-align: center;
  font-size: 1.5rem;
  font-weight: 700;
  color: #667eea;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

/* Featured Filter */
.featured-filter {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  cursor: pointer;
  padding: 0.75rem;
  border-radius: 8px;
  transition: background 0.2s ease;
}

.featured-filter:hover {
  background: #f7fafc;
}

.featured-filter input[type="checkbox"] {
  width: 20px;
  height: 20px;
  accent-color: #667eea;
}

.featured-filter span {
  font-weight: 500;
  color: #4a5568;
}

/* Reset Filters Button */
.reset-filters-btn {
  width: 100%;
  padding: 0.75rem 1rem;
  background: white;
  color: #667eea;
  border: 2px solid #667eea;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  margin-top: 1rem;
}

.reset-filters-btn:hover {
  background: #667eea;
  color: white;
  transform: translateY(-1px);
}

/* Products Content */
.products-content {
  min-width: 0;
}

/* Search and Sort Bar */
.search-sort-bar {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  margin-bottom: 2rem;
  flex-wrap: wrap;
}

.search-box {
  position: relative;
  flex: 1;
  max-width: 400px;
}

.search-input {
  width: 100%;
  padding: 0.75rem 1rem 0.75rem 3rem;
  border: 2px solid #e2e8f0;
  border-radius: 50px;
  font-size: 1rem;
  transition: all 0.2s ease;
  background: white;
}

.search-input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.search-icon {
  position: absolute;
  left: 1rem;
  top: 50%;
  transform: translateY(-50%);
  font-size: 1.2rem;
  color: #a0aec0;
  pointer-events: none;
}

.sort-options {
  display: flex;
  align-items: center;
}

.sort-label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: 500;
  color: #4a5568;
}

.sort-select {
  padding: 0.75rem 1rem;
  border: 2px solid #e2e8f0;
  border-radius: 8px;
  font-size: 0.95rem;
  background: white;
  cursor: pointer;
  outline: none;
  transition: all 0.2s ease;
}

.sort-select:focus {
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

/* Results Info */
.results-info {
  margin-bottom: 2rem;
}

.results-count {
  color: #6c757d;
  font-size: 1rem;
}

.results-count span {
  font-weight: 700;
  color: #2d3748;
}

/* Loading State */
.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 4rem 2rem;
  text-align: center;
}

.loading-spinner {
  width: 50px;
  height: 50px;
  border: 4px solid #f3f3f3;
  border-top: 4px solid #667eea;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 1rem;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

/* Empty State */
.empty-state {
  text-align: center;
  padding: 4rem 2rem;
  background: white;
  border-radius: 16px;
  border: 1px solid #e2e8f0;
}

.empty-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
  opacity: 0.5;
}

.empty-state h3 {
  font-size: 1.5rem;
  color: #2d3748;
  margin-bottom: 0.5rem;
}

.empty-state p {
  color: #6c757d;
  margin-bottom: 2rem;
}

.btn-primary {
  padding: 0.75rem 2rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-primary:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
}

/* Products Grid */
.products-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 2rem;
}

/* Responsive Design */
@media (max-width: 1024px) {
  .products-layout {
    grid-template-columns: 1fr;
    gap: 2rem;
  }

  .filters-sidebar {
    position: static;
    max-height: none;
    order: -1;
  }

  .search-sort-bar {
    flex-direction: column;
    align-items: stretch;
  }

  .search-box {
    max-width: none;
  }
}

@media (max-width: 768px) {
  .page-title {
    font-size: 2rem;
  }

  .page-subtitle {
    font-size: 1rem;
  }

  .products-grid {
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 1.5rem;
  }

  .filters-sidebar {
    padding: 1.5rem;
  }

  .category-item {
    padding: 0.625rem 0.75rem;
  }
}

@media (max-width: 480px) {
  .page-header {
    padding: 2rem 0 1rem;
  }

  .products-grid {
    grid-template-columns: 1fr;
    gap: 1rem;
  }

  .search-sort-bar {
    gap: 1rem;
  }

  .filters-sidebar {
    padding: 1rem;
  }
}
</style>