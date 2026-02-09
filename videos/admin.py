from django.contrib import admin
from .models import Video, UserProfile


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'artist', 'views_count', 'has_video_file', 'created_at']
    list_filter = ['created_at', 'artist']
    search_fields = ['title', 'artist', 'description']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('title', 'artist', 'description')
        }),
        ('Video', {
            'fields': ('video_file', 'video_url'),
            'description': 'Video fayl yoki URL dan birini tanlang'
        }),
        ('Qo\'shimcha', {
            'fields': ('thumbnail', 'duration', 'views_count')
        }),
        ('Vaqt', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'location', 'get_videos_count', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'bio', 'location']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Foydalanuvchi', {
            'fields': ('user',)
        }),
        ('Profil ma\'lumotlari', {
            'fields': ('avatar', 'bio', 'location', 'website', 'phone', 'birth_date')
        }),
        ('Vaqt', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

