<script setup lang="ts">

interface Post {
    id: number
    title: string
    summary: string
}

interface PostsResponse {
    results: Post[]
}

const config = useRuntimeConfig()

const { data } = await useFetch<PostsResponse>(
    `${config.public.apiBase}/posts/`,
    {
        key: 'carousel-posts'
    }
)

const images = [
    `${config.public.staticBase}/images/banner1.jpg`,
    `${config.public.staticBase}/images/banner2.jpg`,
    `${config.public.staticBase}/images/banner3.jpg`
]

const slides = computed(() => {
    return data.value?.results.slice(0, 3) ?? []
})

const currentIndex = ref(0)

const currentPost = computed(() => {
    return slides.value[currentIndex.value]
})

function nextSlide() {
    if (slides.value.length < 2) return

    currentIndex.value =
        (currentIndex.value + 1) % slides.value.length
}

function prevSlide() {
    if (slides.value.length < 2) return

    currentIndex.value =
        (currentIndex.value - 1 + slides.value.length)
        % slides.value.length
}

let timer: number | undefined

onMounted(() => {
    timer = window.setInterval(nextSlide, 5000)
})

onBeforeUnmount(() => {
    window.clearInterval(timer)
})

</script>

<template>
    <section v-if="currentPost" class="post-carousel">

        <img
            :src="images[currentIndex]"
            class="carousel-image"
            alt=""
        />

        <div class="carousel-overlay"></div>

        <div class="carousel-content">

            <span class="carousel-label">
                ПОСЛЕДНИЕ ПУБЛИКАЦИИ
            </span>

            <h2>{{ currentPost.title }}</h2>

            <p>{{ currentPost.summary }}</p>

            <NuxtLink
                :to="`/posts/${currentPost.id}`"
                class="primary-button"
            >
                Читать статью →
            </NuxtLink>

        </div>

        <button
            class="carousel-prev"
            @click="prevSlide"
            aria-label="Предыдущий слайд"
        >
            ❮
        </button>

        <button
            class="carousel-next"
            @click="nextSlide"
            aria-label="Следующий слайд"
        >
            ❯
        </button>

        <div class="carousel-dots">
            <button
                v-for="(_, index) in slides"
                :key="index"
                :class="{ active: currentIndex === index }"
                :aria-label="`Слайд ${index + 1}`"
                @click="currentIndex = index"
            ></button>
        </div>

    </section>
</template>