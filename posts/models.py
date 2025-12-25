from django.db import models
from django.contrib.auth.models import User

class Faction(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=100) 
    
    def __str__(self):
        return self.name

class Post(models.Model):
    POST_TYPES = [
        ('review', 'Обзор'),
        ('question', 'Вопрос'),
        ('guide', 'Гайд'),
    ]
    
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    title = models.CharField(max_length=200)
    content = models.TextField()
    post_type = models.CharField(max_length=20, choices=POST_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    likes_count = models.IntegerField(default=0)
    comments_count = models.IntegerField(default=0)
    factions = models.ManyToManyField(Faction, blank=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title

class PostImage(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='post_images/')
    
    def __str__(self):
        return f"Изображение для {self.post.title}"

class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='post_likes')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'post']

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"Комментарий от {self.user.username}"
    
    @property
    def avatar_url(self):
        try:
            return self.user.profile.avatar.url
        except:
            return '/static/images/userAva.png'
    
    @property
    def subscribers_count(self):
        try:
            return self.user.profile.subscribers_count
        except:
            return 0
    
    @property
    def time_ago(self):
        from django.utils import timezone
        from django.utils.timesince import timesince
        return timesince(self.created_at, timezone.now()) + ' назад'