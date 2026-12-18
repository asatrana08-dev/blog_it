
from django.contrib import admin

from .models import Category, Tag, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'author',
        'category',
        'is_published',
        'created_at'
    )

    list_filter = (
        'is_published',
        'category',
        'created_at'
    )

    search_fields = (
        'title',
        'content',
        'author__username'
    )

    filter_horizontal = ('tags',)

    readonly_fields = ('created_at', 'updated_at')

    list_editable = ('is_published',)
