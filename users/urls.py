from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'users'

urlpatterns = [
    path('auth/', views.auth_view, name='auth'),
    path('logout/', auth_views.LogoutView.as_view(next_page='core:index'), name='logout'),
    path('profile/<str:username>/', views.user_profile, name='profile'),
    path('profile/<str:username>/edit/', views.edit_profile, name='edit_profile'),
    path('subscribe/<int:user_id>/', views.toggle_subscription, name='toggle_subscription'),
]