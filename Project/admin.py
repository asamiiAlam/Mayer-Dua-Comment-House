from django.contrib import admin

# Register your models here.
from . models import Reply,Comment,Blog
class ReplyAdmin(admin.ModelAdmin):
    list_display = ('id', 'content', 'author', 'created_at', 'updated_at')
    list_filter = ('author', 'created_at', 'updated_at')
    search_fields = ('content', 'author__email')
admin.site.register(Reply)


class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'content', 'author', 'blog', 'created_at', 'updated_at')
    list_filter = ('author', 'blog', 'created_at', 'updated_at')
    search_fields = ('content', 'author__email', 'blog__title')
admin.site.register(Comment)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'created_at', 'updated_at')
    list_filter = ('author', 'created_at', 'updated_at')
    search_fields = ('title', 'author__email')

admin.site.register(Blog)