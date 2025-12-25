from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', default='default_avatar.png')
    bio = models.TextField(max_length=500, blank=True)
    subscribers_count = models.IntegerField(default=0)
    subscriptions_count = models.IntegerField(default=0)
    posts_count = models.IntegerField(default=0)
    likes_count = models.IntegerField(default=0)
    last_online = models.DateTimeField(default=timezone.now)
    is_banned = models.BooleanField(default=False)
    
    def __str__(self):
        return self.user.username
    def is_online(self):
        from django.utils import timezone
        from datetime import timedelta
        return self.last_online > timezone.now() - timedelta(minutes=5)

class Subscription(models.Model):
    subscriber = models.ForeignKey(User, on_delete=models.CASCADE, related_name='subscriptions')
    target = models.ForeignKey(User, on_delete=models.CASCADE, related_name='subscribers')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['subscriber', 'target']
    
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.db.models.signals import post_save
from django.dispatch import receiver

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', default='default_avatar.png')
    bio = models.TextField(max_length=500, blank=True)
    subscribers_count = models.IntegerField(default=0)
    subscriptions_count = models.IntegerField(default=0)
    posts_count = models.IntegerField(default=0)
    likes_count = models.IntegerField(default=0)
    last_online = models.DateTimeField(default=timezone.now)
    is_banned = models.BooleanField(default=False)
    
    def __str__(self):
        return self.user.username
    
    def is_online(self):
        return self.last_online > timezone.now() - timezone.timedelta(minutes=5)

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    try:
        instance.profile.save()
    except UserProfile.DoesNotExist:
        UserProfile.objects.create(user=instance)
        
from django.contrib.auth.models import User

def get_or_create_profile(self):
    try:
        return self.profile
    except UserProfile.DoesNotExist:
        return UserProfile.objects.create(user=self)

User.get_or_create_profile = get_or_create_profile