<script setup lang="ts">
const config = useRuntimeConfig()

const currentPage = ref(1)
const pageSize = 6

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
  author: string
  category: Category
  tags: Tag[]
  title: string
  summary: string
  content: string
  image: string
  is_published: boolean
  likes_count: number
  created_at: string
  updated_at: string
}

interface PostsResponse {
  count: number
  next: string | null
  previous: string | null
  results: Post[]
}


const searchInput = ref('')
const searchQuery = ref('')
const selectedCategory = ref('')

let searchTimer: ReturnType<typeof setTimeout>

watch(searchInput, (newValue) => {
  clearTimeout(searchTimer)

  searchTimer = setTimeout(() => {
    searchQuery.value = newValue
  }, 400)
})

const {
  data,
  pending,
  error,
  refresh
} = await useFetch<PostsResponse>(
  `${config.public.apiBase}/posts/`,
  {
    query: {
      search: searchQuery,
      category__slug: selectedCategory,
      page: currentPage
    }
  }
)
const totalPages = computed(() => {
    return Math.ceil(
        (data.value?.count ?? 0) / pageSize
    )
})
function changePage(page: number) {
    if (page < 1 || page > totalPages.value) {
        return
    }

    currentPage.value = page
}
watch(
    [searchQuery, selectedCategory],
    () => {
        currentPage.value = 1
    },
    { flush: 'sync' }
)

const { data: categories } = await useFetch<Category[]>(
  `${config.public.apiBase}/categories/`
)

function selectCategory(slug: string) {
  selectedCategory.value = slug
}
</script>

<template>
  <main>
  <div class="page">

    

    <PostCarousel />

    

      <section class="hero">
        <div>
          <span class="hero-label">
            👋 Личный IT-блог
          </span>

          <h1>
            Привет! Я пишу<br>
            о <span>разработке.</span>
          </h1>

          <p class="hero-description">
            Django, Python, Nuxt и всё, что встречается
            мне по пути. Здесь я собираю свой опыт,
            заметки и полезные материалы.
          </p>

          <div class="hero-actions">
            <a href="#articles" class="primary-button">
              Читать статьи
            </a>

            <NuxtLink to="/about" class="secondary-link">
              Обо мне →
            </NuxtLink>
          </div>
        </div>

        <div class="hero-card">
          <div class="hero-circle" />

          <div class="hero-code">
            <p>
              <span class="code-orange">const</span>
              blog = {
            </p>

            <p>&nbsp;&nbsp;backend: "Django",</p>
            <p>&nbsp;&nbsp;frontend: "Nuxt",</p>
            <p>&nbsp;&nbsp;coffee: true</p>

            <p>}</p>
          </div>
        </div>
      </section>

<section id="articles" class="articles">
  
  <div class="section-heading">
    <div>
      <h2>Последние статьи</h2>
      <p>Разработка, технологии и мой опыт</p>
    </div>

    <p v-if="data">
      {{ data.count }} статей
    </p>
  </div>

  <div class="blog-tools">
    <div class="search-box">
      <span class="search-icon">⌕</span>

      <input
        v-model="searchInput"
        type="text"
        placeholder="Найти статью..."
      >
    </div>

    <div class="categories">
      <button
        :class="{ active: selectedCategory === '' }"
        @click="selectCategory('')"
      >
        Все
      </button>

      <button
        v-for="category in categories"
        :key="category.id"
        :class="{ active: selectedCategory === category.slug }"
        @click="selectCategory(category.slug)"
      >
        {{ category.name }}
      </button>
    </div>
  </div>

  <p v-if="error" class="status error">
    Не удалось загрузить статьи.
  </p>

  <div v-else class="posts-area">
    <div
      v-if="data?.results.length"
      class="posts-grid"
      :class="{ 'posts-loading': pending }"
    >
      <PostCard
        v-for="post in data.results"
        :key="post.id"
        :post="post"
      />
    </div>

    <div
      v-else-if="!pending"
      class="empty-state"
    >
      <span>⌕</span>
      <h3>Ничего не найдено</h3>
      <p>
        Попробуй изменить запрос или выбрать другую категорию.
      </p>
    </div>
  </div>
<div
    v-if="totalPages > 1"
    class="pagination"
>
    <button
        :disabled="currentPage === 1"
        @click="changePage(currentPage - 1)"
    >
        ←
    </button>

    <button
        v-for="page in totalPages"
        :key="page"
        :class="{ active: currentPage === page }"
        @click="changePage(page)"
    >
        {{ page }}
    </button>

    <button
        :disabled="currentPage === totalPages"
        @click="changePage(currentPage + 1)"
    >
        →
    </button>
</div>
</section>

  

    

  </div>
    </main>
</template>