from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.template.loader import render_to_string
from .models import Comment
from django.http import JsonResponse
from .forms import PostForm, ImageUploadForm
from .models import Post, PostImage, Like, Comment, Faction

@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            factions_data = request.POST.get('factions', '')
            if factions_data:
                factions_ids = [fid.strip() for fid in factions_data.split(',') if fid.strip().isdigit()]
                for faction_id in factions_ids:
                    try:
                        faction = Faction.objects.get(id=int(faction_id))
                        post.factions.add(faction)
                    except (ValueError, Faction.DoesNotExist):
                        pass
        
            images = request.FILES.getlist('images')
            for image in images:
                PostImage.objects.create(post=post, image=image)
        
            request.user.profile.posts_count += 1
            request.user.profile.save()
            
            return redirect('core:index')
        else:
            print("Form errors:", form.errors)
    else:
        form = PostForm()
    
    factions = Faction.objects.all()
    return render(request, 'posts/create_post.html', {'form': form, 'factions': factions})

@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    
    if request.method == 'POST':
        request.user.profile.posts_count -= 1
        request.user.profile.likes_count -= post.likes_count
        request.user.profile.save()
        
        post.delete()
        return redirect('users:profile', username=request.user.username)
    
    return render(request, 'posts/confirm_delete.html', {'post': post})
@login_required
def toggle_like(request, post_id):
    if request.method == 'POST':
        post = get_object_or_404(Post, id=post_id)
        
        like, created = Like.objects.get_or_create(
            user=request.user,
            post=post
        )
        
        if not created:
            like.delete()
            post.likes_count -= 1
            liked = False
        else:
            post.likes_count += 1
            liked = True
        
        post.save()
        
        post.author.profile.likes_count += 1 if created else -1
        post.author.profile.save()
        
        return JsonResponse({'liked': liked, 'likes_count': post.likes_count})
    
    return JsonResponse({'error': 'Invalid request'}, status=400)

@login_required
def add_comment(request, post_id):
    if request.method == 'POST':
        post = get_object_or_404(Post, id=post_id)
        content = request.POST.get('content', '').strip()
        
        if content:
            comment = Comment.objects.create(
                post=post,
                user=request.user,
                content=content
            )
            post.comments_count += 1
            post.save()
            
            comment_html = render_to_string('posts/comment_item.html', {
                'comment': comment,
                'user': request.user
            })
            
            return JsonResponse({
                'success': True,
                'comment_html': comment_html,
                'comments_count': post.comments_count
            })
    
    return JsonResponse({'error': 'Invalid comment'}, status=400)

def get_comments(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    comments = post.comments.all()
    comments_html = render_to_string('posts/comments_list.html', {
        'comments': comments,
        'user': request.user
    })
    
    return JsonResponse({
        'success': True,
        'comments_html': comments_html,
        'comments_count': comments.count()
    })

@login_required
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    if comment.user != request.user:
        return JsonResponse({'error': 'Permission denied'}, status=403)
    
    if request.method == 'POST':
        post = comment.post
        comment.delete()
        post.comments_count -= 1
        post.save()
        
        return JsonResponse({
            'success': True,
            'comments_count': post.comments_count
        })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)