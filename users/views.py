from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.utils import timezone
from rest_framework_simplejwt.tokens import RefreshToken
from .forms import CustomUserCreationForm, UserProfileForm
from .models import UserProfile, Subscription
from posts.models import Post

def auth_view(request):
    if request.method == 'POST':
        if 'login' in request.POST:
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                UserProfile.objects.get_or_create(user=user)
                
                profile = user.profile
                profile.last_online = timezone.now()
                profile.save()
                
                return redirect('core:index')
            else:
                return render(request, 'core/auth.html', {'error': 'Неверный логин или пароль'})
        
        elif 'register' in request.POST:
            form = CustomUserCreationForm(request.POST)
            if form.is_valid():
                user = form.save()
                UserProfile.objects.get_or_create(user=user)
                
                login(request, user)
                return redirect('core:index')
            else:
                return render(request, 'core/auth.html', {'form': form, 'show_register': True})
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'core/auth.html', {'form': form})

@login_required
def user_profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    is_owner = request.user == profile_user
    
    if is_owner:
        profile = profile_user.profile
        profile.last_online = timezone.now()
        profile.save()
    
    posts = Post.objects.filter(author=profile_user).order_by('-created_at')
    
    is_subscribed = False
    if not is_owner:
        is_subscribed = Subscription.objects.filter(
            subscriber=request.user,
            target=profile_user
        ).exists()
    
    context = {
        'profile_user': profile_user,
        'posts': posts,
        'is_owner': is_owner,
        'is_subscribed': is_subscribed,
    }
    return render(request, 'users/profile.html', context)

@login_required
def toggle_subscription(request, user_id):
    if request.method == 'POST':
        target_user = get_object_or_404(User, id=user_id)
        
        subscription, created = Subscription.objects.get_or_create(
            subscriber=request.user,
            target=target_user
        )
        
        if not created:
            subscription.delete()
            target_user.profile.subscribers_count -= 1
            request.user.profile.subscriptions_count -= 1
            is_subscribed = False
        else:
            target_user.profile.subscribers_count += 1
            request.user.profile.subscriptions_count += 1
            is_subscribed = True
        
        target_user.profile.save()
        request.user.profile.save()
        
        return JsonResponse({'is_subscribed': is_subscribed})
    
    return JsonResponse({'error': 'Invalid request'}, status=400)


@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            return redirect('users:profile', username=request.user.username)
    else:
        form = UserProfileForm(instance=request.user.profile)
    
    return render(request, 'users/edit_profile.html', {'form': form})
@login_required
def edit_profile(request, username):
    if request.user.username != username:
        return redirect('users:profile', username=request.user.username)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            return redirect('users:profile', username=request.user.username)
    else:
        form = UserProfileForm(instance=request.user.profile)
    
    return render(request, 'users/edit_profile.html', {'form': form})