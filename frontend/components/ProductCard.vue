<template>
  <div class="product-card">
    <div class="product-badge" v-if="product.is_featured">⭐ Featured</div>
    <div class="product-image">
      <img
        :src="product.image_url || getDefaultImage()"
        :alt="product.name"
        @error="handleImageError"
      />
      <div class="product-overlay">
        <button @click="quickView" class="quick-view-btn">
          👁️ Quick View
        </button>
      </div>
    </div>
    <div class="product-details">
      <div class="product-category">{{ product.category }}</div>
      <h3 class="product-name">{{ product.name }}</h3>
      <p class="product-description">{{ truncatedDescription }}</p>

      <div class="product-rating" v-if="product.rating">
        <span class="stars">{{ getStars(product.rating) }}</span>
        <span class="rating-text">({{ product.rating }}/5)</span>
      </div>

      <div class="product-footer">
        <div class="price-section">
          <span class="current-price">${{ formatPrice(product.price) }}</span>
          <span class="original-price" v-if="product.original_price && product.original_price > product.price">
            ${{ formatPrice(product.original_price) }}
          </span>
        </div>

        <div class="stock-info" :class="{ 'low-stock': product.stock < 10 }">
          <span v-if="product.stock > 0">{{ product.stock }} in stock</span>
          <span v-else class="out-of-stock">Out of Stock</span>
        </div>

        <div class="product-actions">
          <button @click="viewDetails" class="btn-details">
            View Details
          </button>
          <button
            @click="addToCart"
            class="btn-cart"
            :disabled="product.stock === 0"
            :class="{ 'disabled': product.stock === 0 }"
          >
            <span class="cart-icon">🛒</span>
            {{ product.stock === 0 ? 'Out of Stock' : 'Add to Cart' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { computed } from 'vue';
import { useRouter } from 'vue-router';
import { useCartStore } from '../stores/cart';

export default {
  name: 'ProductCard',
  props: {
    product: {
      type: Object,
      required: true,
    },
  },
  setup(props) {
    const router = useRouter();
    const cartStore = useCartStore();

    const truncatedDescription = computed(() => {
      if (!props.product.description) return '';
      return props.product.description.length > 120
        ? props.product.description.substring(0, 120) + '...'
        : props.product.description;
    });

    const formatPrice = (price) => {
      return new Intl.NumberFormat('en-US', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2,
      }).format(price);
    };

    const getStars = (rating) => {
      const fullStars = Math.floor(rating);
      const halfStar = rating % 1 >= 0.5 ? '⭐' : '';
      return '⭐'.repeat(fullStars) + halfStar + '☆'.repeat(5 - Math.ceil(rating));
    };

    const getDefaultImage = () => {
      return `https://picsum.photos/400/300?random=${props.product.id}`;
    };

    const handleImageError = (event) => {
      event.target.src = getDefaultImage();
    };

    const viewDetails = () => {
      router.push(`/products/${props.product.id}`);
    };

    const quickView = () => {
      // For now, just navigate to details. In a real app, this would open a modal
      router.push(`/products/${props.product.id}`);
    };

    const addToCart = async () => {
      try {
        if (props.product.stock > 0) {
          cartStore.addToCart(props.product);
          // Show success message instead of alert
          showNotification('Product added to cart successfully!', 'success');
        }
      } catch (error) {
        console.error('Error adding to cart:', error);
        showNotification('Failed to add product to cart', 'error');
      }
    };

    const showNotification = (message, type) => {
      // Simple notification implementation
      const notification = document.createElement('div');
      notification.className = `notification notification-${type}`;
      notification.textContent = message;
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
      `;

      document.body.appendChild(notification);

      setTimeout(() => {
        notification.remove();
      }, 3000);
    };

    return {
      truncatedDescription,
      formatPrice,
      getStars,
      getDefaultImage,
      handleImageError,
      viewDetails,
      quickView,
      addToCart,
    };
  },
};
</script>

<style scoped>
.product-card {
  background: white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.07);
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  border: 1px solid #e2e8f0;
  display: flex;
  flex-direction: column;
  height: 100%;
}

.product-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
  border-color: #667eea;
}

.product-badge {
  position: absolute;
  top: 12px;
  left: 12px;
  background: linear-gradient(135deg, #ffd700, #ffed4e);
  color: #1a202c;
  padding: 0.25rem 0.75rem;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: 600;
  z-index: 2;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.product-image {
  position: relative;
  width: 100%;
  height: 280px;
  overflow: hidden;
  background: #f8f9fa;
}

.product-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.product-card:hover .product-image img {
  transform: scale(1.05);
}

.product-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(to bottom, transparent 0%, rgba(0,0,0,0.1) 100%);
  opacity: 0;
  transition: opacity 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
}

.product-card:hover .product-overlay {
  opacity: 1;
}

.quick-view-btn {
  background: rgba(255, 255, 255, 0.95);
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  font-weight: 600;
  color: #2d3748;
  cursor: pointer;
  transform: translateY(20px);
  transition: all 0.3s ease;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.product-card:hover .quick-view-btn {
  transform: translateY(0);
}

.quick-view-btn:hover {
  background: white;
  box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
}

.product-details {
  padding: 1.5rem;
  flex: 1;
  display: flex;
  flex-direction: column;
}

.product-category {
  color: #667eea;
  font-size: 0.875rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 0.5rem;
}

.product-name {
  font-size: 1.25rem;
  font-weight: 700;
  color: #2d3748;
  margin-bottom: 0.75rem;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.product-description {
  color: #4a5568;
  font-size: 0.9rem;
  line-height: 1.5;
  margin-bottom: 1rem;
  flex: 1;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.product-rating {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 1rem;
}

.stars {
  font-size: 1rem;
  letter-spacing: 1px;
}

.rating-text {
  color: #6c757d;
  font-size: 0.875rem;
  font-weight: 500;
}

.product-footer {
  border-top: 1px solid #e2e8f0;
  padding-top: 1rem;
  margin-top: auto;
}

.price-section {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin-bottom: 0.75rem;
}

.current-price {
  font-size: 1.5rem;
  font-weight: 800;
  color: #2d3748;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.original-price {
  font-size: 1rem;
  color: #a0aec0;
  text-decoration: line-through;
  font-weight: 500;
}

.stock-info {
  font-size: 0.875rem;
  margin-bottom: 1rem;
  font-weight: 500;
}

.stock-info:not(.low-stock) {
  color: #48bb78;
}

.low-stock {
  color: #ed8936;
}

.out-of-stock {
  color: #f56565;
  font-weight: 600;
}

.product-actions {
  display: flex;
  gap: 0.75rem;
}

.btn-details {
  flex: 1;
  padding: 0.75rem 1rem;
  background: white;
  color: #667eea;
  border: 2px solid #667eea;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  font-size: 0.9rem;
}

.btn-details:hover {
  background: #667eea;
  color: white;
  transform: translateY(-1px);
  box-shadow: 0 4px 8px rgba(102, 126, 234, 0.3);
}

.btn-cart {
  flex: 1.5;
  padding: 0.75rem 1rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  font-size: 0.9rem;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.btn-cart:hover:not(.disabled) {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
}

.btn-cart.disabled {
  background: #cbd5e0;
  color: #a0aec0;
  cursor: not-allowed;
  transform: none;
}

.cart-icon {
  font-size: 1rem;
}

/* Responsive Design */
@media (max-width: 768px) {
  .product-image {
    height: 220px;
  }

  .product-details {
    padding: 1rem;
  }

  .product-name {
    font-size: 1.1rem;
  }

  .current-price {
    font-size: 1.25rem;
  }

  .product-actions {
    flex-direction: column;
  }

  .btn-details,
  .btn-cart {
    flex: none;
  }
}

@media (max-width: 480px) {
  .product-image {
    height: 200px;
  }

  .product-details {
    padding: 0.75rem;
  }

  .btn-details,
  .btn-cart {
    padding: 0.625rem 0.75rem;
    font-size: 0.85rem;
  }
}
</style>
