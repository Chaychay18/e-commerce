<template>
  <div class="product-detail">
    <!-- Breadcrumb Navigation -->
    <nav class="breadcrumb">
      <div class="container">
        <router-link to="/" class="breadcrumb-link">Home</router-link>
        <span class="breadcrumb-separator">›</span>
        <router-link to="/products" class="breadcrumb-link">Products</router-link>
        <span class="breadcrumb-separator">›</span>
        <span class="breadcrumb-current">{{ product?.name || 'Product' }}</span>
      </div>
    </nav>

    <div class="container">
      <!-- Loading State -->
      <div v-if="loading" class="loading-container">
        <div class="loading-spinner"></div>
        <p>Loading product details...</p>
      </div>

      <!-- Product Found -->
      <div v-else-if="product" class="product-container">
        <!-- Product Images Section -->
        <div class="product-images">
          <div class="main-image-container">
            <img
              :src="currentImage || getDefaultImage(product.id)"
              :alt="product.name"
              class="main-image"
              @error="handleImageError"
            />
            <div class="image-overlay" v-if="product.is_featured">
              <span class="featured-badge">⭐ Featured</span>
            </div>
          </div>

          <!-- Thumbnail Gallery -->
          <div class="thumbnail-gallery" v-if="productImages.length > 1">
            <div
              v-for="(image, index) in productImages"
              :key="index"
              class="thumbnail"
              :class="{ active: currentImage === image }"
              @click="setCurrentImage(image)"
            >
              <img :src="image || getDefaultImage(product.id + index)" :alt="`${product.name} ${index + 1}`" />
            </div>
          </div>
        </div>

        <!-- Product Information -->
        <div class="product-info">
          <!-- Category and Basic Info -->
          <div class="product-header">
            <div class="product-category">{{ product.category }}</div>
            <h1 class="product-title">{{ product.name }}</h1>
            <div class="product-rating" v-if="product.rating">
              <span class="stars">{{ getStars(product.rating) }}</span>
              <span class="rating-text">{{ product.rating }}/5.0</span>
              <span class="review-count">({{ product.review_count || 0 }} reviews)</span>
            </div>
          </div>

          <!-- Price Section -->
          <div class="price-section">
            <div class="price-row">
              <span class="current-price">${{ formatPrice(product.price) }}</span>
              <span class="original-price" v-if="product.original_price && product.original_price > product.price">
                ${{ formatPrice(product.original_price) }}
              </span>
              <span class="discount-percentage" v-if="product.original_price && product.original_price > product.price">
                Save {{ Math.round(((product.original_price - product.price) / product.original_price) * 100) }}%
              </span>
            </div>
            <div class="price-info">
              <span class="tax-info">Including all taxes</span>
              <span class="shipping-info" v-if="product.price >= 50">✓ Free Shipping</span>
            </div>
          </div>

          <!-- Product Description -->
          <div class="description-section">
            <h3>Description</h3>
            <p class="product-description">{{ product.description }}</p>

            <!-- Product Features -->
            <div class="product-features" v-if="product.features">
              <h4>Key Features</h4>
              <ul class="features-list">
                <li v-for="feature in product.features" :key="feature">
                  ✓ {{ feature }}
                </li>
              </ul>
            </div>
          </div>

          <!-- Stock Information -->
          <div class="stock-section">
            <div class="stock-status" :class="{ 'low-stock': product.stock < 10, 'in-stock': product.stock >= 10 }">
              <span class="stock-icon">{{ product.stock > 0 ? '✓' : '✗' }}</span>
              <span class="stock-text">
                {{ product.stock > 0 ? `${product.stock} units in stock` : 'Out of Stock' }}
              </span>
            </div>
            <div class="delivery-info" v-if="product.stock > 0">
              <span class="delivery-icon">🚚</span>
              <span class="delivery-text">Usually ships within 1-2 business days</span>
            </div>
          </div>

          <!-- Quantity and Actions -->
          <div class="actions-section">
            <div class="quantity-selector">
              <label class="quantity-label">Quantity:</label>
              <div class="quantity-controls">
                <button
                  @click="decreaseQuantity"
                  class="quantity-btn"
                  :disabled="quantity <= 1"
                >
                  −
                </button>
                <input
                  type="number"
                  v-model.number="quantity"
                  min="1"
                  :max="product.stock"
                  class="quantity-input"
                />
                <button
                  @click="increaseQuantity"
                  class="quantity-btn"
                  :disabled="quantity >= product.stock"
                >
                  +
                </button>
              </div>
            </div>

            <div class="action-buttons">
              <button
                @click="addToCart"
                class="btn-add-to-cart"
                :disabled="product.stock === 0"
                :class="{ disabled: product.stock === 0 }"
              >
                <span class="btn-icon">🛒</span>
                {{ product.stock === 0 ? 'Out of Stock' : 'Add to Cart' }}
              </button>

              <button @click="buyNow" class="btn-buy-now" :disabled="product.stock === 0">
                <span class="btn-icon">⚡</span>
                Buy Now
              </button>
            </div>

            <div class="action-links">
              <button @click="addToWishlist" class="wishlist-btn">
                <span class="heart-icon">♡</span>
                Add to Wishlist
              </button>
            </div>
          </div>

          <!-- Product Highlights -->
          <div class="highlights-section">
            <div class="highlight-item">
              <span class="highlight-icon">🔒</span>
              <span class="highlight-text">Secure Payment</span>
            </div>
            <div class="highlight-item">
              <span class="highlight-icon">🔄</span>
              <span class="highlight-text">30-Day Return Policy</span>
            </div>
            <div class="highlight-item">
              <span class="highlight-icon">📞</span>
              <span class="highlight-text">24/7 Customer Support</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Product Not Found -->
      <div v-else class="not-found-container">
        <div class="not-found-content">
          <div class="not-found-icon">📦</div>
          <h2>Product Not Found</h2>
          <p>Sorry, we couldn't find the product you're looking for.</p>
          <router-link to="/products" class="btn-browse-products">
            Browse All Products
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '../services/api'
import { useCartStore } from '../stores/cart'

const route = useRoute()
const router = useRouter()
const cartStore = useCartStore()

// State
const loading = ref(true)
const product = ref(null)
const quantity = ref(1)
const currentImage = ref(null)

// Computed
const productImages = computed(() => {
  if (!product.value) return []

  const images = [product.value.image_url]

  // Add placeholder images for demo
  for (let i = 1; i < 4; i++) {
    images.push(`https://picsum.photos/600/600?random=${product.value.id + i}`)
  }

  return images
})

// Methods
const formatPrice = (price) => {
  return new Intl.NumberFormat('en-US', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(price)
}

const getStars = (rating) => {
  const fullStars = Math.floor(rating)
  const halfStar = rating % 1 >= 0.5 ? '⭐' : ''
  return '⭐'.repeat(fullStars) + halfStar + '☆'.repeat(5 - Math.ceil(rating))
}

const getDefaultImage = (seed) => {
  return `https://picsum.photos/600/600?random=${seed}`
}

const handleImageError = (event) => {
  event.target.src = getDefaultImage(product.value?.id || Date.now())
}

const setCurrentImage = (image) => {
  currentImage.value = image
}

const decreaseQuantity = () => {
  if (quantity.value > 1) {
    quantity.value--
  }
}

const increaseQuantity = () => {
  if (product.value && quantity.value < product.value.stock) {
    quantity.value++
  }
}

const addToCart = async () => {
  if (!product.value || product.value.stock === 0) return

  try {
    // Add multiple items if quantity > 1
    for (let i = 0; i < quantity.value; i++) {
      cartStore.addToCart(product.value)
    }

    showNotification(`${quantity.value} ${product.value.name}(s) added to cart!`, 'success')
  } catch (error) {
    console.error('Error adding to cart:', error)
    showNotification('Failed to add product to cart', 'error')
  }
}

const buyNow = async () => {
  if (!product.value || product.value.stock === 0) return

  try {
    // Add to cart first
    for (let i = 0; i < quantity.value; i++) {
      cartStore.addToCart(product.value)
    }

    // Redirect to cart
    router.push('/cart')
  } catch (error) {
    console.error('Error processing buy now:', error)
    showNotification('Failed to process purchase', 'error')
  }
}

const addToWishlist = () => {
  if (!product.value) return

  // For now, just show a notification
  showNotification(`${product.value.name} added to wishlist!`, 'success')
}

const showNotification = (message, type) => {
  // Simple notification implementation
  const notification = document.createElement('div')
  notification.className = `notification notification-${type}`
  notification.textContent = message
  notification.style.cssText = `
    position: fixed;
    bottom: 20px;
    right: 20px;
    padding: 1rem 1.5rem;
    background: ${type === 'success' ? '#48bb78' : '#f56565'};
    color: white;
    border-radius: 8px;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    z-index: 9999;
    font-weight: 500;
  `

  document.body.appendChild(notification)

  setTimeout(() => {
    notification.remove()
  }, 3000)
}

// Lifecycle
onMounted(async () => {
  try {
    const response = await api.getProduct(route.params.id)
    product.value = response.data

    // Set initial image
    if (productImages.value.length > 0) {
      currentImage.value = productImages.value[0]
    }
  } catch (error) {
    console.error('Error loading product:', error)
    product.value = null
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.product-detail {
  min-height: 100vh;
  background: #f8f9fa;
}

/* Breadcrumb */
.breadcrumb {
  background: white;
  border-bottom: 1px solid #e2e8f0;
  padding: 1rem 0;
}

.breadcrumb .container {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;
}

.breadcrumb-link {
  color: #667eea;
  text-decoration: none;
  font-weight: 500;
  transition: color 0.2s;
}

.breadcrumb-link:hover {
  color: #5a67d8;
}

.breadcrumb-separator {
  color: #a0aec0;
  font-weight: 600;
}

.breadcrumb-current {
  color: #4a5568;
  font-weight: 500;
}

/* Loading Container */
.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 400px;
  gap: 1rem;
}

.loading-spinner {
  width: 50px;
  height: 50px;
  border: 4px solid #f3f3f3;
  border-top: 4px solid #667eea;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

/* Product Container */
.product-container {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4rem;
  padding: 3rem 0;
  align-items: start;
}

/* Product Images */
.product-images {
  position: sticky;
  top: 120px;
}

.main-image-container {
  position: relative;
  background: white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.08);
  margin-bottom: 1rem;
}

.main-image {
  width: 100%;
  height: 600px;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.image-overlay {
  position: absolute;
  top: 1rem;
  left: 1rem;
}

.featured-badge {
  background: linear-gradient(135deg, #ffd700, #ffed4e);
  color: #1a202c;
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-size: 0.875rem;
  font-weight: 600;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

/* Thumbnail Gallery */
.thumbnail-gallery {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 0.75rem;
}

.thumbnail {
  aspect-ratio: 1;
  border-radius: 8px;
  overflow: hidden;
  cursor: pointer;
  border: 3px solid transparent;
  transition: all 0.2s ease;
  background: white;
}

.thumbnail:hover {
  border-color: #e2e8f0;
  transform: scale(1.05);
}

.thumbnail.active {
  border-color: #667eea;
  box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
}

.thumbnail img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Product Information */
.product-info {
  background: white;
  border-radius: 16px;
  padding: 2.5rem;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.07);
  border: 1px solid #e2e8f0;
}

/* Product Header */
.product-header {
  margin-bottom: 2rem;
}

.product-category {
  color: #667eea;
  font-size: 0.875rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 0.75rem;
}

.product-title {
  font-size: 2.5rem;
  font-weight: 800;
  color: #2d3748;
  margin-bottom: 1rem;
  line-height: 1.2;
}

.product-rating {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.stars {
  font-size: 1.1rem;
  letter-spacing: 1px;
}

.rating-text {
  font-weight: 600;
  color: #2d3748;
}

.review-count {
  color: #6c757d;
  font-size: 0.9rem;
}

/* Price Section */
.price-section {
  background: linear-gradient(135deg, #f7fafc 0%, #edf2f7 100%);
  border-radius: 12px;
  padding: 1.5rem;
  margin-bottom: 2rem;
  border: 1px solid #e2e8f0;
}

.price-row {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 0.75rem;
}

.current-price {
  font-size: 2.5rem;
  font-weight: 800;
  color: #2d3748;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.original-price {
  font-size: 1.5rem;
  color: #a0aec0;
  text-decoration: line-through;
  font-weight: 500;
}

.discount-percentage {
  background: #48bb78;
  color: white;
  padding: 0.25rem 0.75rem;
  border-radius: 20px;
  font-size: 0.875rem;
  font-weight: 600;
}

.price-info {
  display: flex;
  gap: 1rem;
  font-size: 0.9rem;
}

.tax-info {
  color: #6c757d;
}

.shipping-info {
  color: #48bb78;
  font-weight: 600;
}

/* Description Section */
.description-section {
  margin-bottom: 2rem;
}

.description-section h3 {
  font-size: 1.5rem;
  font-weight: 700;
  color: #2d3748;
  margin-bottom: 1rem;
}

.product-description {
  color: #4a5568;
  line-height: 1.7;
  font-size: 1.05rem;
  margin-bottom: 1.5rem;
}

.product-features h4 {
  font-size: 1.1rem;
  font-weight: 600;
  color: #2d3748;
  margin-bottom: 0.75rem;
}

.features-list {
  list-style: none;
  padding: 0;
}

.features-list li {
  padding: 0.5rem 0;
  color: #4a5568;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.features-list li:first-child {
  color: #48bb78;
  font-weight: 600;
}

/* Stock Section */
.stock-section {
  background: #f7fafc;
  border-radius: 12px;
  padding: 1.5rem;
  margin-bottom: 2rem;
  border: 1px solid #e2e8f0;
}

.stock-status {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin-bottom: 0.75rem;
  padding: 0.75rem;
  border-radius: 8px;
}

.stock-status.in-stock {
  background: rgba(72, 187, 120, 0.1);
  color: #22543d;
}

.stock-status.low-stock {
  background: rgba(237, 137, 54, 0.1);
  color: #9c4221;
}

.stock-icon {
  font-size: 1.2rem;
  font-weight: bold;
}

.stock-text {
  font-weight: 600;
}

.delivery-info {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  color: #4a5568;
  font-size: 0.95rem;
}

.delivery-icon {
  font-size: 1.1rem;
}

/* Actions Section */
.actions-section {
  margin-bottom: 2rem;
}

.quantity-selector {
  margin-bottom: 2rem;
}

.quantity-label {
  display: block;
  font-weight: 600;
  color: #2d3748;
  margin-bottom: 0.75rem;
}

.quantity-controls {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  border: 2px solid #e2e8f0;
  border-radius: 8px;
  background: white;
  padding: 0.25rem;
  max-width: 200px;
}

.quantity-btn {
  width: 40px;
  height: 40px;
  border: none;
  background: transparent;
  border-radius: 6px;
  font-size: 1.5rem;
  color: #4a5568;
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
}

.quantity-btn:hover:not(:disabled) {
  background: #f7fafc;
  color: #667eea;
}

.quantity-btn:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}

.quantity-input {
  flex: 1;
  text-align: center;
  border: none;
  font-size: 1.1rem;
  font-weight: 600;
  color: #2d3748;
  outline: none;
  width: 80px;
}

.action-buttons {
  display: grid;
  grid-template-columns: 1.5fr 1fr;
  gap: 1rem;
  margin-bottom: 1rem;
}

.btn-add-to-cart {
  padding: 1rem 1.5rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1.1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.btn-add-to-cart:hover:not(.disabled) {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
}

.btn-add-to-cart.disabled {
  background: #cbd5e0;
  color: #a0aec0;
  cursor: not-allowed;
}

.btn-buy-now {
  padding: 1rem 1.5rem;
  background: #48bb78;
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1.1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.btn-buy-now:hover:not(:disabled) {
  background: #38a169;
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(72, 187, 120, 0.3);
}

.btn-icon {
  font-size: 1rem;
}

.action-links {
  text-align: center;
}

.wishlist-btn {
  background: transparent;
  border: none;
  color: #667eea;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
}

.wishlist-btn:hover {
  color: #5a67d8;
}

.heart-icon {
  font-size: 1.2rem;
}

/* Highlights Section */
.highlights-section {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  padding-top: 2rem;
  border-top: 1px solid #e2e8f0;
}

.highlight-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  gap: 0.5rem;
}

.highlight-icon {
  font-size: 2rem;
}

.highlight-text {
  font-size: 0.9rem;
  font-weight: 600;
  color: #4a5568;
}

/* Not Found */
.not-found-container {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 400px;
  padding: 2rem;
}

.not-found-content {
  text-align: center;
  background: white;
  border-radius: 16px;
  padding: 3rem;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.07);
  border: 1px solid #e2e8f0;
  max-width: 400px;
}

.not-found-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
  opacity: 0.5;
}

.not-found-content h2 {
  font-size: 1.8rem;
  color: #2d3748;
  margin-bottom: 1rem;
}

.not-found-content p {
  color: #6c757d;
  margin-bottom: 2rem;
}

.btn-browse-products {
  display: inline-block;
  padding: 0.75rem 2rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  text-decoration: none;
  border-radius: 8px;
  font-weight: 600;
  transition: all 0.2s ease;
}

.btn-browse-products:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
}

/* Responsive Design */
@media (max-width: 1024px) {
  .product-container {
    gap: 3rem;
  }

  .product-images {
    position: static;
  }

  .product-info {
    padding: 2rem;
  }
}

@media (max-width: 768px) {
  .product-container {
    grid-template-columns: 1fr;
    gap: 2rem;
    padding: 2rem 0;
  }

  .product-title {
    font-size: 2rem;
  }

  .main-image {
    height: 400px;
  }

  .current-price {
    font-size: 2rem;
  }

  .action-buttons {
    grid-template-columns: 1fr;
    gap: 0.75rem;
  }

  .highlights-section {
    grid-template-columns: 1fr;
    gap: 1rem;
  }

  .breadcrumb .container {
    font-size: 0.8rem;
  }
}

@media (max-width: 480px) {
  .product-info {
    padding: 1.5rem;
  }

  .main-image {
    height: 300px;
  }

  .thumbnail-gallery {
    grid-template-columns: repeat(3, 1fr);
  }

  .product-title {
    font-size: 1.75rem;
  }

  .current-price {
    font-size: 1.75rem;
  }

  .quantity-controls {
    max-width: 150px;
  }
}
</style>