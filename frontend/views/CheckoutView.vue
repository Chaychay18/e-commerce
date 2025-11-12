<template>
  <div class="checkout-page">
    <div class="container">
      <h1 class="page-title">Checkout</h1>

      <div v-if="orderPlaced" class="success-message">
        <h2>✓ Order Placed Successfully!</h2>
        <p>Order ID: #{{ orderId }}</p>
        <p>Thank you for your purchase. You can view your order in the Orders page.</p>
        <router-link to="/orders" class="btn btn-primary">View Orders</router-link>
        <router-link to="/products" class="btn btn-outline">Continue Shopping</router-link>
      </div>

      <div v-else class="checkout-container">
        <div class="checkout-form">
          <h2>Shipping Information</h2>
          <form @submit.prevent="placeOrder">
            <div class="form-group">
              <label>Full Name</label>
              <input type="text" v-model="shippingInfo.fullName" required class="form-input" />
            </div>

            <div class="form-group">
              <label>Address</label>
              <input type="text" v-model="shippingInfo.address" required class="form-input" />
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>City</label>
                <input type="text" v-model="shippingInfo.city" required class="form-input" />
              </div>

              <div class="form-group">
                <label>Postal Code</label>
                <input type="text" v-model="shippingInfo.postalCode" required class="form-input" />
              </div>
            </div>

            <div class="form-group">
              <label>Phone Number</label>
              <input type="tel" v-model="shippingInfo.phone" required class="form-input" />
            </div>

            <h2 class="mt-2">Payment Method</h2>
            <div class="payment-methods">
              <label class="payment-option">
                <input type="radio" value="card" v-model="paymentMethod" />
                <span>Credit/Debit Card</span>
              </label>
              <label class="payment-option">
                <input type="radio" value="cash" v-model="paymentMethod" />
                <span>Cash on Delivery</span>
              </label>
            </div>

            <button type="submit" class="btn btn-success btn-block" :disabled="loading">
              {{ loading ? 'Processing...' : 'Place Order' }}
            </button>
          </form>
        </div>

        <div class="order-summary">
          <h2>Order Summary</h2>
          <div class="summary-items">
            <div v-for="item in cartStore.items" :key="item.id" class="summary-item">
              <span>{{ item.name }} × {{ item.quantity }}</span>
              <span>${{ (item.price * item.quantity).toFixed(2) }}</span>
            </div>
          </div>
          <div class="summary-total">
            <span>Total:</span>
            <span>${{ cartStore.total.toFixed(2) }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useCartStore } from '../stores/cart'
import api from '../services/api'

const router = useRouter()
const cartStore = useCartStore()

const loading = ref(false)
const orderPlaced = ref(false)
const orderId = ref(null)

const shippingInfo = ref({
  fullName: '',
  address: '',
  city: '',
  postalCode: '',
  phone: ''
})

const paymentMethod = ref('card')

const placeOrder = async () => {
  loading.value = true

  try {
    const orderData = {
      items: cartStore.items.map(item => ({
        product_id: item.id,
        quantity: item.quantity,
        price: item.price
      }))
    }

    const response = await api.createOrder(orderData)
    orderId.value = response.data.id
    orderPlaced.value = true
    cartStore.clearCart()
  } catch (error) {
    console.error('Error placing order:', error)
    alert('Failed to place order. Please try again.')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.checkout-page {
  padding: 2rem 0;
}

.page-title {
  font-size: 2.5rem;
  margin-bottom: 2rem;
  color: var(--dark);
}

.success-message {
  text-align: center;
  padding: 3rem;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.success-message h2 {
  color: var(--success);
  margin-bottom: 1rem;
}

.success-message p {
  margin-bottom: 0.5rem;
  color: #666;
}

.success-message .btn {
  margin: 0.5rem;
}

.checkout-container {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 2rem;
}

.checkout-form {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.checkout-form h2 {
  margin-bottom: 1.5rem;
  color: var(--dark);
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 600;
  color: var(--dark);
}

.form-input {
  width: 100%;
  padding: 0.875rem;
  border: 2px solid var(--border);
  border-radius: 8px;
  font-size: 1rem;
  transition: border-color 0.2s;
}

.form-input:focus {
  outline: none;
  border-color: var(--primary);
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

.payment-methods {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin-bottom: 2rem;
}

.payment-option {
  display: flex;
  align-items: center;
  padding: 1rem;
  border: 2px solid var(--border);
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s;
}

.payment-option:hover {
  border-color: var(--primary);
}

.payment-option input[type="radio"] {
  margin-right: 0.75rem;
  cursor: pointer;
}

.order-summary {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  height: fit-content;
  position: sticky;
  top: 100px;
}

.order-summary h2 {
  margin-bottom: 1.5rem;
  color: var(--dark);
}

.summary-items {
  margin-bottom: 1.5rem;
}

.summary-item {
  display: flex;
  justify-content: space-between;
  padding: 0.75rem 0;
  border-bottom: 1px solid var(--border);
}

.summary-total {
  display: flex;
  justify-content: space-between;
  font-size: 1.5rem;
  font-weight: bold;
  color: var(--dark);
  padding-top: 1rem;
  border-top: 2px solid var(--dark);
}

@media (max-width: 768px) {
  .checkout-container {
    grid-template-columns: 1fr;
  }

  .form-row {
    grid-template-columns: 1fr;
  }

  .order-summary {
    position: static;
  }
}
</style>