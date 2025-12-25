from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import UserProfile, Subscription

class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False

class CustomUserAdmin(UserAdmin):
    inlines = [UserProfileInline]
    list_display = ['username', 'email', 'is_staff', 'profile_status']
    
    def profile_status(self, obj):
        return "Заблокирован" if obj.profile.is_banned else "Активен"
    profile_status.short_description = 'Статус'

admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
