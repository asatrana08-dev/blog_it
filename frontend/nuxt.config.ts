import { defineNuxtConfig } from 'nuxt/config'

export default defineNuxtConfig({
  compatibilityDate: '2026-01-01',

  devtools: {
    enabled: true
  },

  css: [
    '~/assets/css/main.css'
  ],
  routeRules: {
    '/dashboard': { ssr: false },
    '/dashboard/**': { ssr: false }
},

  runtimeConfig: {
    public: {
      apiBase: 'http://127.0.0.1:8000/api',
      staticBase: 'http://127.0.0.1:8000/static'
    }
  }
})