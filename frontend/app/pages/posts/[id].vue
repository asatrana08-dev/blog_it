<script setup lang="ts">
const route = useRoute()
const config = useRuntimeConfig()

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

const { data: post, pending, error } = await useFetch<Post>(
  `${config.public.apiBase}/posts/${route.params.id}/`
)
</script>

<template>

  <main class="article-page">
  <div class="page">

    

    

      <NuxtLink to="/" class="back-link">
        ← Все статьи
      </NuxtLink>

      <p v-if="pending" class="status">
        Загружаем статью...
      </p>

      <p v-else-if="error" class="status error">
        Не удалось загрузить статью.
      </p>

      <article v-else-if="post">

        <header class="article-header">

          <span class="category">
            {{ post.category.name }}
          </span>

          <h1>
            {{ post.title }}
          </h1>

          <p class="article-summary">
            {{ post.summary }}
          </p>

          <div class="article-info">
            <span>
              {{ post.author }}
            </span>

            <span>•</span>

            <span>
              {{
                new Date(post.created_at)
                  .toLocaleDateString('ru-RU')
              }}
            </span>
          </div>

        </header>

        <img
          v-if="post.image"
          :src="post.image"
          :alt="post.title"
          class="article-image"
        >

        <div class="article-content">
          {{ post.content }}
        </div>

        <div class="article-tags">
          <span
            v-for="tag in post.tags"
            :key="tag.id"
          >
            #{{ tag.name }}
          </span>
        </div>

      </article>

    



  </div>
  </main>
</template>