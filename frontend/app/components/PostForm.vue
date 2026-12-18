
<script setup lang="ts">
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

interface PostData {
  id?: number
  title: string
  summary: string
  content: string
  image: string
  category: Category
  tags: Tag[]
  is_published: boolean
}

const props = defineProps<{
  post?: PostData
}>()

const config = useRuntimeConfig()
const router = useRouter()

const title = ref(props.post?.title ?? '')
const summary = ref(props.post?.summary ?? '')
const content = ref(props.post?.content ?? '')
const image = ref(props.post?.image ?? '')
const categoryId = ref<number | null>(props.post?.category?.id ?? null)
const selectedTags = ref<number[]>(props.post?.tags?.map(tag => tag.id) ?? [])
const isPublished = ref(props.post?.is_published ?? true)

const categories = ref<Category[]>([])
const tags = ref<Tag[]>([])
const loading = ref(false)
const errorMessage = ref('')

onMounted(async () => {
  try {
    const [categoryData, tagData] = await Promise.all([
      $fetch<Category[]>(`${config.public.apiBase}/categories/`),
      $fetch<Tag[]>(`${config.public.apiBase}/tags/`)
    ])

    categories.value = categoryData
    tags.value = tagData
  } catch {
    errorMessage.value = 'Не удалось загрузить категории и теги.'
  }
})

async function savePost() {
  const token = localStorage.getItem('accessToken')

  if (!token) {
    await router.push('/login')
    return
  }

  if (categoryId.value === null) {
    errorMessage.value = 'Выбери категорию.'
    return
  }

  loading.value = true
  errorMessage.value = ''

  const body = {
    title: title.value,
    summary: summary.value,
    content: content.value,
    image: image.value,
    category_id: categoryId.value,
    tag_ids: selectedTags.value,
    is_published: isPublished.value
  }

  try {
    if (props.post?.id) {
      await $fetch(
        `${config.public.apiBase}/posts/${props.post.id}/`,
        {
          method: 'PATCH',
          headers: {
            Authorization: `Bearer ${token}`
          },
          body
        }
      )
    } else {
      await $fetch(
        `${config.public.apiBase}/posts/`,
        {
          method: 'POST',
          headers: {
            Authorization: `Bearer ${token}`
          },
          body
        }
      )
    }

    await router.push('/dashboard')
  } catch (error: any) {
    if (error?.status === 401 || error?.statusCode === 401) {
      errorMessage.value = 'Сессия истекла. Войди снова.'
    } else if (error?.status === 403 || error?.statusCode === 403) {
      errorMessage.value = 'Нет прав на изменение статей.'
    } else {
      errorMessage.value = 'Не удалось сохранить статью. Проверь поля.'
    }
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <form class="post-form" @submit.prevent="savePost">
    <div class="form-group">
      <label for="post-title">Название статьи</label>
      <input
        id="post-title"
        v-model="title"
        type="text"
        placeholder="Например, Основы Django REST Framework"
        required
      >
    </div>

    <div class="form-group">
      <label for="post-summary">Краткое описание</label>
      <textarea
        id="post-summary"
        v-model="summary"
        rows="3"
        placeholder="О чём эта статья?"
        required
      />
    </div>

    <div class="form-group">
      <label for="post-content">Содержание</label>
      <textarea
        id="post-content"
        v-model="content"
        rows="12"
        placeholder="Напиши текст статьи..."
        required
      />
    </div>

    <div class="form-group">
      <label for="post-image">Ссылка на изображение</label>
      <input
        id="post-image"
        v-model="image"
        type="url"
        placeholder="https://example.com/image.jpg"
      >
    </div>

    <div class="form-group">
      <label for="post-category">Категория</label>
      <select
        id="post-category"
        v-model="categoryId"
        required
      >
        <option :value="null" disabled>Выбери категорию</option>
        <option
          v-for="category in categories"
          :key="category.id"
          :value="category.id"
        >
          {{ category.name }}
        </option>
      </select>
    </div>

    <div class="form-group">
      <label>Теги</label>
      <div class="form-tags">
        <label
          v-for="tag in tags"
          :key="tag.id"
          class="tag-checkbox"
        >
          <input
            v-model="selectedTags"
            type="checkbox"
            :value="tag.id"
          >
          {{ tag.name }}
        </label>
      </div>
    </div>

    <label class="publish-checkbox">
      <input v-model="isPublished" type="checkbox">
      Опубликовать статью
    </label>

    <p v-if="errorMessage" class="login-error">
      {{ errorMessage }}
    </p>

    <div class="form-actions">
      <button
        type="submit"
        class="primary-button form-submit"
        :disabled="loading"
      >
        {{ loading ? 'Сохраняем...' : 'Сохранить статью' }}
      </button>

      <NuxtLink to="/dashboard" class="form-cancel">
        Отмена
      </NuxtLink>
    </div>
  </form>
</template>
