<template>
  <div class="auth-page">
    <div class="container">
      <div class="auth-card">
        <h1 class="auth-title">Create Account</h1>
        <p class="auth-subtitle">Join us today</p>

        <div v-if="error" class="error-message">{{ error }}</div>

        <form @submit.prevent="handleRegister" class="auth-form">
          <div class="form-group">
            <label>Username</label>
            <input 
              type="text" 
              v-model="userData.username" 
              required 
              class="form-input"
              placeholder="Choose a username"
            />
          </div>

          <div class="form-group">
            <label>Email</label>
            <input 
              type="email" 
              v-model="userData.email" 
              required 
              class="form-input"
              placeholder="your@email.com"
            />
          </div>

          <div class="form-group">
            <label>Password</label>
            <input 
              type="password" 
              v-model="userData.password" 
              required 
              class="form-input"
              placeholder="Create a strong password"
              minlength="6"
            />
          </div>

          <div class="form-group">
            <label>Confirm Password</label>
            <input 
              type="password" 
              v-model="confirmPassword" 
              required 
              class="form-input"
              placeholder="Confirm your password"
            />
          </div>

          <button type="submit" class="btn btn-primary btn-block" :disabled="loading">
            {{ loading ? 'Creating Account...' : 'Register' }}
          </button>
        </form>

        <div class="auth-footer">
          <p>Already have an account? <router-link to="/login">Login here</router-link></p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/user'

const router = useRouter()
const userStore = useUserStore()

const loading = ref(false)
const error = ref('')

const userData = ref({
  username: '',
  email: '',
  password: ''
})

const confirmPassword = ref('')

const handleRegister = async () => {
  loading.value = true
  error.value = ''

  // Validate passwords match
  if (userData.value.password !== confirmPassword.value) {
    error.value = 'Passwords do not match'
    loading.value = false
    return
  }

  // Validate password length
  if (userData.value.password.length < 6) {
    error.value = 'Password must be at least 6 characters long'
    loading.value = false
    return
  }

  try {
    await userStore.register(userData.value)
    router.push('/')
  } catch (err) {
    error.value = err.response?.data?.detail || 'Registration failed. Please try again.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-page {
  padding: 2rem 0;
  min-height: 80vh;
  display: flex;
  align-items: center;
}

.auth-card {
  max-width: 500px;
  margin: 0 auto;
  background: white;
  padding: 3rem;
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0,0,0,0.1);
}

.auth-title {
  text-align: center;
  font-size: 2rem;
  margin-bottom: 0.5rem;
  color: var(--dark);
}

.auth-subtitle {
  text-align: center;
  color: var(--secondary);
  margin-bottom: 2rem;
}

.auth-form {
  margin-bottom: 1.5rem;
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

.error-message {
  background: #fee;
  color: var(--danger);
  padding: 0.875rem;
  border-radius: 8px;
  margin-bottom: 1rem;
  border-left: 4px solid var(--danger);
}

.btn-block {
  width: 100%;
  padding: 1rem;
  font-size: 1.125rem;
  font-weight: 600;
}

.auth-footer {
  text-align: center;
  padding-top: 1.5rem;
  border-top: 1px solid var(--border);
}

.auth-footer a {
  color: var(--primary);
  font-weight: 600;
  text-decoration: none;
}

.auth-footer a:hover {
  text-decoration: underline;
}
</style>