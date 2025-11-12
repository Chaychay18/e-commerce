<template>
  <div class="cart-page">
    <div class="container">
      <h1 class="page-title">Shopping Cart</h1>

      <div v-if="cartStore.items.length === 0" class="empty-cart">
        <p>Your cart is empty</p>
        <router-link to="/products" class="btn btn-primary">Start Shopping</router-link>
      </div>

      <div v-else class="cart-container">
        <div class="cart-items">
          <div v-for="item in cartStore.items" :key="item.id" class="cart-item">
            <img :src="item.image_url" :alt="item.name" class="cart-item-image" />
            
            <div class="cart-item-details">
              <h3>{{ item.name }}</h3>
              <p class="item-price">${{ item.price.toFixed(2) }}</p>
            </div>

            <div class="cart-item-quantity">
              <button @click="updateQuantity(item.id, item.quantity - 1)" class="btn-quantity">-</button>
              <span>{{ item.quantity }}</span>
              <button @click="updateQuantity(item.id, item.quantity + 1)" class="btn-quantity">+</button>
            </div>

            <div class="cart-item-total">
              <p>${{ (item.price * item.quantity).toFixed(2) }}</p>
            </div>

            <button @click="removeItem(item.id)" class="btn-remove">✕</button>
          </div>
        </div>

        <div class="cart-summary">
          <h2>Order Summary</h2>
          <div class="summary-row">
            <span>Subtotal:</span>
            <span>${{ cartStore.total.toFixed(2) }}</span>
          </div>
          <div class="summary-row">
            <span>Shipping:</span>
            <span>Free</span>
          </div>
          <div class="summary-row total">
            <span>Total:</span>
            <span>${{ cartStore.total.toFixed(2) }}</span>
          </div>
          <router-link to="/checkout" class="btn btn-success btn-block">
            Proceed to Checkout
          </router-link>
          <router-link to="/products" class="btn btn-outline btn-block">
            Continue Shopping
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useCartStore } from '../stores/cart'

const cartStore = useCartStore()

const updateQuantity = (id, quantity) => {
  cartStore.updateQuantity(id, quantity)
}

const removeItem = (id) => {
  if (confirm('Remove this item from cart?')) {
    cartStore.removeFromCart(id)
  }
}
</script>

<style scoped>
.cart-page {
  padding: 2rem 0;
}

.page-title {
  font-size: 2.5rem;
  margin-bottom: 2rem;
  color: var(--dark);
}

.empty-cart {
  text-align: center;
  padding: 4rem 0;
}

.empty-cart p {
  font-size: 1.25rem;
  color: #666;
  margin-bottom: 1.5rem;
}

.cart-container {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 2rem;
}

.cart-items {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.cart-item {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.cart-item-image {
  width: 100px;
  height: 100px;
  object-fit: cover;
  border-radius: 8px;
}

.cart-item-details {
  flex: 1;
}

.cart-item-details h3 {
  margin-bottom: 0.5rem;
  color: var(--dark);
}

.item-price {
  color: var(--primary);
  font-weight: 600;
}

.cart-item-quantity {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.btn-quantity {
  width: 32px;
  height: 32px;
  border: 2px solid var(--border);
  background: white;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s;
}

.btn-quantity:hover {
  border-color: var(--primary);
  color: var(--primary);
}

.cart-item-total {
  font-size: 1.25rem;
  font-weight: bold;
  color: var(--dark);
  min-width: 100px;
  text-align: right;
}

.btn-remove {
  width: 32px;
  height: 32px;
  border: none;
  background: var(--danger);
  color: white;
  border-radius: 50%;
  cursor: pointer;
  transition: all 0.2s;
}

.btn-remove:hover {
  background: #c0392b;
  transform: scale(1.1);
}

.cart-summary {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  height: fit-content;
  position: sticky;
  top: 100px;
}

.cart-summary h2 {
  margin-bottom: 1.5rem;
  color: var(--dark);
}

.summary-row {
  display: flex;
  justify-content: space-between;
  padding: 0.75rem 0;
  border-bottom: 1px solid var(--border);
}

.summary-row.total {
  font-size: 1.5rem;
  font-weight: bold;
  color: var(--dark);
  border-bottom: none;
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 2px solid var(--dark);
}

.btn-block {
  width: 100%;
  margin-top: 1rem;
}

@media (max-width: 768px) {
  .cart-container {
    grid-template-columns: 1fr;
  }

  .cart-item {
    flex-direction: column;
    text-align: center;
  }

  .cart-summary {
    position: static;
  }
}
</style>