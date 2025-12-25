from django.urls import path
from . import views

app_name = 'posts'

urlpatterns = [
    path('create/', views.create_post, name='create_post'),
    path('like/<int:post_id>/', views.toggle_like, name='toggle_like'),
    path('comment/add/<int:post_id>/', views.add_comment, name='add_comment'),
    path('comments/<int:post_id>/', views.get_comments, name='get_comments'),
    path('comment/delete/<int:comment_id>/', views.delete_comment, name='delete_comment'),
    path('delete/<int:post_id>/', views.delete_post, name='delete_post'),
]