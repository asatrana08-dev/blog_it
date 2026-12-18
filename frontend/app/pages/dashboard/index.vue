
<script setup lang="ts">
const config = useRuntimeConfig()
const router = useRouter()


const currentPage = ref(1)
const totalPosts = ref(0)
const pageSize = 6

const totalPages = computed(() => {
    return Math.ceil(totalPosts.value / pageSize)
})

async function changePage(page: number) {
    if (
        page < 1 ||
        page > totalPages.value ||
        page === currentPage.value ||
        loading.value
    ) {
        return
    }

    currentPage.value = page

    await loadPosts()
}

interface Category {
  id: number
  name: string
  slug: string
}

interface Post {
  id: number
  title: string
  summary: string
  category: Category
  is_published: boolean
  created_at: string
}

interface PostsResponse {
  count: number
  next: string | null
  previous: string | null
  results: Post[]
}

const posts = ref<Post[]>([])
const loading = ref(true)
const errorMessage = ref('')
const deletingId = ref<number | null>(null)

onMounted(() => {
  loadPosts()
})

async function loadPosts() {
  const token = localStorage.getItem('accessToken')

  if (!token) {
    await router.replace('/login')
    return
  }

  loading.value = true
  errorMessage.value = ''

  try {
    const response = await $fetch<PostsResponse>(
      `${config.public.apiBase}/posts/`,
      {
        headers: {
          Authorization: `Bearer ${token}`
        },
        query: {
          page: currentPage.value
        }
      }
    )

    posts.value = response.results
    totalPosts.value = response.count
  } catch (error: any) {
    if (error?.statusCode === 401 || error?.status === 401) {
      localStorage.removeItem('accessToken')
      localStorage.removeItem('refreshToken')
      await router.replace('/login')
    } else {
      errorMessage.value = 'Не удалось загрузить статьи.'
    }
  } finally {
    loading.value = false
  }
}

async function deletePost(id: number) {
  const confirmed = window.confirm(
    'Ты уверен, что хочешь удалить статью?'
  )

  if (!confirmed) return

  const token = localStorage.getItem('accessToken')

  if (!token) {
    await router.push('/login')
    return
  }

  deletingId.value = id
  errorMessage.value = ''

  try {
    await $fetch(
      `${config.public.apiBase}/posts/${id}/`,
      {
        method: 'DELETE',
        headers: {
          Authorization: `Bearer ${token}`
        }
      }
    )

    if (posts.value.length === 1 && currentPage.value > 1) {
    currentPage.value--
}

await loadPosts()
  } catch (error) {
    errorMessage.value = 'Не удалось удалить статью.'
  } finally {
    deletingId.value = null
  }
}

function logout() {
  localStorage.removeItem('accessToken')
  localStorage.removeItem('refreshToken')
  router.push('/login')
}
</script>

<template>
  <main class="dashboard-page">
  <div class="page">
    

    
      <div class="dashboard-heading">
        <div>
          <span class="dashboard-label">Управление блогом</span>
          <h1>Мои статьи</h1>
          <p>
    Всего публикаций: {{ totalPosts }}
</p>
          <p>Создавай и редактируй публикации DevSpace.</p>
        </div>

        <NuxtLink to="/dashboard/create" class="primary-button">
          + Новая статья
        </NuxtLink>
      </div>

      <p v-if="loading" class="status">
        Загружаем статьи...
      </p>

      <p v-if="errorMessage" class="status error">
        {{ errorMessage }}
      </p>

      <div v-if="!loading" class="dashboard-list">
        <div
          v-for="post in posts"
          :key="post.id"
          class="dashboard-post"
        >
          <div class="dashboard-post-info">
            <div class="dashboard-post-meta">
              <span class="category">
                {{ post.category?.name || 'Без категории' }}
              </span>

              <span
                class="post-status"
                :class="{ draft: !post.is_published }"
              >
                {{ post.is_published ? 'Опубликовано' : 'Черновик' }}
              </span>
            </div>

            <h2>{{ post.title }}</h2>
            <p>{{ post.summary }}</p>
          </div>

          <div class="dashboard-actions">
            <NuxtLink
              :to="`/dashboard/edit/${post.id}`"
              class="edit-button"
            >
              Редактировать
            </NuxtLink>

            <button
              class="delete-button"
              :disabled="deletingId === post.id"
              @click="deletePost(post.id)"
            >
              {{ deletingId === post.id ? 'Удаляем...' : 'Удалить' }}
            </button>
          </div>
        </div>

        <div
          v-if="posts.length === 0"
          class="empty-state"
        >
          <h3>Пока нет статей</h3>
          <p>Создай первую публикацию.</p>
        </div>
      </div>
    <nav
    v-if="totalPages > 1"
    class="pagination"
    aria-label="Страницы публикаций"
>
    <button
        :disabled="currentPage === 1 || loading"
        @click="changePage(currentPage - 1)"
    >
        ←
    </button>

    <button
        v-for="page in totalPages"
        :key="page"
        :class="{ active: currentPage === page }"
        :disabled="loading"
        @click="changePage(page)"
    >
        {{ page }}
    </button>

    <button
        :disabled="currentPage === totalPages || loading"
        @click="changePage(currentPage + 1)"
    >
        →
    </button>
</nav>
  </div>
  </main>
</template>
