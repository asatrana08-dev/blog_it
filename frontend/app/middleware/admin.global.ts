export default defineNuxtRouteMiddleware(async (to) => {
    if (import.meta.server) return

    const config = useRuntimeConfig()

    const isAdmin = useState<boolean>('isAdmin', () => false)

    const token = localStorage.getItem('accessToken')

    const isDashboard = /^\/dashboard(\/|$)/i.test(to.path)

    if (!token) {
        isAdmin.value = false

        if (isDashboard) {
            return navigateTo('/login')
        }

        return
    }

    try {
        const profile = await $fetch<{
            is_staff: boolean
        }>(
            `${config.public.apiBase}/auth/profile/`,
            {
                headers: {
                    Authorization: `Bearer ${token}`
                }
            }
        )

        isAdmin.value = profile.is_staff

        if (isDashboard && !isAdmin.value) {
            return navigateTo('/')
        }

    } catch (error: any) {
        isAdmin.value = false

        if (error?.status === 401) {
            localStorage.removeItem('accessToken')

            if (isDashboard) {
                return navigateTo('/login')
            }

            return
        }

        if (isDashboard) {
            return navigateTo('/')
        }
    }
})