<template>
  <div class="orders-page">
    <div class="container">
      <h1 class="page-title">My Orders</h1>

      <div v-if="loading" class="text-center">Loading orders...</div>

      <div v-else-if="orders.length === 0" class="empty-orders">
        <p>You haven't placed any orders yet.</p>
        <router-link to="/products" class="btn btn-primary">Start Shopping</router-link>
      </div>

      <div v-else class="orders-list">
        <div v-for="order in orders" :key="order.id" class="order-card">
          <div class="order-header">
            <div>
              <h3>Order #{{ order.id }}</h3>
              <p class="order-date">{{ formatDate(order.created_at) }}</p>
            </div>
            <div class="order-status" :class="order.status">
              {{ order.status.toUpperCase() }}
            </div>
          </div>

          <div class="order-items">
            <div v-for="item in order.items" :key="item.id" class="order-item">
              <span>Product ID: {{ item.product_id }}</span>
              <span>Quantity: {{ item.quantity }}</span>
              <span>${{ item.price.toFixed(2) }}</span>
            </div>
          </div>

          <div class="order-footer">
            <span class="order-total">Total: ${{ order.total_amount.toFixed(2) }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const loading = ref(true)
const orders = ref([])

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', { 
    year: 'numeric', 
    month: 'long', 
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

onMounted(async () => {
  try {
    const response = await api.getOrders()
    orders.value = response.data
  } catch (error) {
    console.error('Error loading orders:', error)
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.orders-page {
  padding: 2rem 0;
}

.page-title {
  font-size: 2.5rem;
  margin-bottom: 2rem;
  color: var(--dark);
}

.empty-orders {
  text-align: center;
  padding: 4rem 0;
}

.empty-orders p {
  font-size: 1.25rem;
  color: #666;
  margin-bottom: 1.5rem;
}

.orders-list {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.order-card {
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  overflow: hidden;
}

.order-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem;
  background: var(--light);
  border-bottom: 1px solid var(--border);
}

.order-header h3 {
  color: var(--dark);
  margin-bottom: 0.25rem;
}

.order-date {
  color: #666;
  font-size: 0.875rem;
}

.order-status {
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-size: 0.875rem;
  font-weight: 600;
}

.order-status.pending {
  background: #fff3cd;
  color: #856404;
}

.order-status.completed {
  background: #d4edda;
  color: #155724;
}

.order-status.cancelled {
  background: #f8d7da;
  color: #721c24;
}

.order-items {
  padding: 1.5rem;
}

.order-item {
  display: flex;
  justify-content: space-between;
  padding: 0.75rem 0;
  border-bottom: 1px solid var(--border);
}

.order-item:last-child {
  border-bottom: none;
}

.order-footer {
  padding: 1.5rem;
  background: var(--light);
  text-align: right;
  border-top: 1px solid var(--border);
}

.order-total {
  font-size: 1.5rem;
  font-weight: bold;
  color: var(--dark);
}
</style>