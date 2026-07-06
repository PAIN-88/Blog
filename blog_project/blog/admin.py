from django.contrib import admin
from .models import Category, Post, Comment



@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name','slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title','author','category','is_published','created_at')
    list_filter = ('is_published','category','created_at')
    search_fields = ('title','content')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author','post','created_at')
    search_fields = ('content','author__username')
    readonly_fields = ('created_at',)