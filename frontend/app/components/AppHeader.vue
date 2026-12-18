<script setup lang="ts">
const isAdmin = useState<boolean>('isAdmin', () => false)
</script>
<template>
    <header class="header">

        <NuxtLink to="/" class="logo">
            DevSpace<span class="logo-dot">.</span>
        </NuxtLink>

        <nav>
            <NuxtLink to="/">
                Главная
            </NuxtLink>

            <NuxtLink to="/about">
                Обо мне
            </NuxtLink>

            <NuxtLink 
            v-if="isAdmin"
            to="/dashboard">
            
                Управление
            </NuxtLink>
        </nav>

    </header>
</template>