from rest_framework import viewsets, filters
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend

from .models import Post, Category, Tag
from .serializers import (
    PostSerializer,
    CategorySerializer,
    TagSerializer,
)
from .permissions import IsAdminOrReadOnly


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    pagination_class = None


class TagViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [AllowAny]
    pagination_class = None


class PostViewSet(viewsets.ModelViewSet):
    serializer_class = PostSerializer
    permission_classes = [IsAdminOrReadOnly]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = {
        'category__slug': ['exact'],
        'tags__slug': ['exact'],
    }

    search_fields = [
        'title',
        'summary',
        'content',
        'author__username',
    ]

    ordering_fields = [
        'created_at',
        'updated_at',
        'title',
    ]

    ordering = ['-created_at']

    def get_queryset(self):
        queryset = Post.objects.select_related(
            'author',
            'category'
        ).prefetch_related('tags')

        if (
            self.request.user.is_authenticated
            and self.request.user.is_staff
        ):
            return queryset

        return queryset.filter(is_published=True)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)