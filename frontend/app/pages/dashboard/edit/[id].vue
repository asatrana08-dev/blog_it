
<script setup lang="ts">
const route = useRoute()
const config = useRuntimeConfig()
const router = useRouter()

interface Category {
  id: number
  name: string
  slug: string
}

interface Tag {
  id: number
  name: string
  slug: string
}

interface Post {
  id: number
  title: string
  summary: string
  content: string
  image: string
  category: Category
  tags: Tag[]
  is_published: boolean
}

const post = ref<Post | null>(null)
const loading = ref(true)
const errorMessage = ref('')

onMounted(async () => {
  const token = localStorage.getItem('accessToken')

  if (!token) {
    await router.replace('/login')
    return
  }

  try {
    post.value = await $fetch<Post>(
      `${config.public.apiBase}/posts/${route.params.id}/`,
      {
        headers: {
          Authorization: `Bearer ${token}`
        }
      }
    )
  } catch {
    errorMessage.value = 'Не удалось загрузить статью.'
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <main class="editor-page">
  <div class="page">
    

    
      <NuxtLink to="/dashboard" class="back-link">
        ← Назад к статьям
      </NuxtLink>

      <h1>Редактирование статьи</h1>

      <p v-if="loading" class="status">
        Загружаем статью...
      </p>

      <p v-else-if="errorMessage" class="status error">
        {{ errorMessage }}
      </p>

      <PostForm
        v-else-if="post"
        :post="post"
      />
    
  </div>
  </main>
</template>
