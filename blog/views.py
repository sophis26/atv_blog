from django.shortcuts import render
from blog.models import Post

# Create your views here.

def posts_view(request): 
    posts = Post.objects.all().order_by('titulo')

    return render ( request, 'posts.html', {'posts': posts})
