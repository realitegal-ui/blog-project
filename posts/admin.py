from django.contrib import admin
from.models import Post

class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'body','date_created', 'author']

admin.site.register(Post, PostAdmin)
