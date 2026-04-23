from django.contrib import admin
from blog.models import Categoria
from blog.models import Post

class CategoriaAdmin(admin.ModelAdmin): 
    list_display = ('nome',)
    search_fields = ('nome',)

class PostAdmin (admin.ModelAdmin): 
    list_display = ('titulo', 'conteudo', 'dataPublicacao', 'autor', 'photo', 'categoria')
    search_fields = ('titulo',)

admin.site.register(Categoria, CategoriaAdmin)
admin.site.register(Post, PostAdmin)


# Register your models here.
