from rest_framework.routers import DefaultRouter

from .views import (
    PostViewSet,
    CategoryViewSet,
    TagViewSet,
)

router = DefaultRouter()

router.register('posts', PostViewSet, basename='post')
router.register('categories', CategoryViewSet)
router.register('tags', TagViewSet)

urlpatterns = router.urls