from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db import models
from posts.models import Post
from users.models import User

def index(request):
    posts = Post.objects.all().order_by('-created_at')
    
    top_authors = User.objects.filter(
        subscribers__isnull=False
    ).annotate(
        subs_count=models.Count('subscribers')
    ).order_by('-subs_count')[:3]
    
    context = {
        'posts': posts,
        'top_authors': top_authors,
    }
    return render(request, 'core/index.html', context)

@login_required
def create_post_redirect(request):
    return redirect('posts:create_post')