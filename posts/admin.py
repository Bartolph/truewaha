from django.contrib import admin
from .models import Faction, Post, PostImage, Like, Comment

@admin.register(Faction)
class FactionAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']
    
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'post_type', 'created_at', 'likes_count']
    list_filter = ['post_type', 'created_at']
    search_fields = ['title', 'content', 'author__username']
    
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['post', 'user', 'created_at']
    search_fields = ['content', 'user__username']