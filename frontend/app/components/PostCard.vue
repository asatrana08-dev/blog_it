<script setup lang="ts">
defineProps<{
post: {
    id: number
    title: string
    summary: string
    author: string
    image: string
    created_at: string

    category: {
    id: number
    name: string
    slug: string
    }

    tags: {
    id: number
    name: string
    slug: string
    }[]
}
}>()
</script>

<template>
<article class="post-card">
    <img
    v-if="post.image"
    :src="post.image"
    :alt="post.title"
    class="post-image"
    >

    <div class="post-content">
    <div class="post-meta">
        <span class="category">
        {{ post.category.name }}
        </span>

        <span>
        {{ new Date(post.created_at).toLocaleDateString('ru-RU') }}
        </span>
    </div>

    <h2>{{ post.title }}</h2>

    <p>{{ post.summary }}</p>

    <div class="tags">
        <span
        v-for="tag in post.tags"
        :key="tag.id"
        >
        #{{ tag.name }}
        </span>
    </div>

    <NuxtLink
        :to="`/posts/${post.id}`"
        class="read-more"
    >
        Читать статью →
    </NuxtLink>
    </div>
</article>
</template>