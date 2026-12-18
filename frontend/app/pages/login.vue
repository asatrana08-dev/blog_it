
<script setup lang="ts">
const config = useRuntimeConfig()
const router = useRouter()

const username = ref('')
const password = ref('')
const loading = ref(false)
const errorMessage = ref('')

async function login() {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await $fetch<{
      access: string
      refresh: string
    }>(
      `${config.public.apiBase}/auth/login/`,
      {
        method: 'POST',
        body: {
          username: username.value,
          password: password.value
        }
      }
    )

    localStorage.setItem('accessToken', response.access)
    localStorage.setItem('refreshToken', response.refresh)

    await router.push('/dashboard')
  } catch {
    errorMessage.value = 'Неверный логин или пароль'
  } finally {
    loading.value = false
  }
}
</script>

<template>

  <main class="login-page">
  <div class="page">
    

    
      <div class="login-card">
        <span class="login-label">Панель управления</span>

        <h1>Вход</h1>
        <p class="login-description">
          Авторизация владельца DevSpace
        </p>

        <form @submit.prevent="login">
          <div class="form-group">
            <label for="username">Логин</label>
            <input
              id="username"
              v-model="username"
              type="text"
              placeholder="Логин администратора"
              autocomplete="username"
              required
            >
          </div>

          <div class="form-group">
            <label for="password">Пароль</label>
            <input
              id="password"
              v-model="password"
              type="password"
              placeholder="Пароль"
              autocomplete="current-password"
              required
            >
          </div>

          <p v-if="errorMessage" class="login-error">
            {{ errorMessage }}
          </p>

          <button
            type="submit"
            class="login-button"
            :disabled="loading"
          >
            {{ loading ? 'Входим...' : 'Войти' }}
          </button>
        </form>
      </div>
    
  </div>

  </main>
</template>
