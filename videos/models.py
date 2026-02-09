from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


class Video(models.Model):
    title = models.CharField(max_length=200, verbose_name="Nomi")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    video_file = models.FileField(upload_to='videos/', blank=True, null=True, verbose_name="Video fayl")
    video_url = models.URLField(blank=True, null=True, verbose_name="Video URL (ixtiyoriy)")
    thumbnail = models.ImageField(upload_to='thumbnails/', blank=True, null=True, verbose_name="Rasm")
    artist = models.CharField(max_length=100, blank=True, verbose_name="Ijrochi")
    duration = models.CharField(max_length=20, blank=True, verbose_name="Davomiyligi")
    views_count = models.IntegerField(default=0, verbose_name="Ko'rishlar soni")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='videos', verbose_name="Foydalanuvchi", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan sana")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan sana")

    class Meta:
        verbose_name = "Video"
        verbose_name_plural = "Videolar"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('video_detail', kwargs={'pk': self.pk})
    
    def has_video_file(self):
        """Video fayl borligini tekshirish"""
        return bool(self.video_file)
    
    def has_video_url(self):
        """Video URL borligini tekshirish"""
        return bool(self.video_url)


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name="Foydalanuvchi")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="Profil rasmi")
    bio = models.TextField(max_length=500, blank=True, verbose_name="Bio")
    location = models.CharField(max_length=100, blank=True, verbose_name="Manzil")
    website = models.URLField(blank=True, verbose_name="Veb-sayt")
    birth_date = models.DateField(blank=True, null=True, verbose_name="Tug'ilgan sana")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Telefon")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan sana")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan sana")

    class Meta:
        verbose_name = "Foydalanuvchi profili"
        verbose_name_plural = "Foydalanuvchi profillari"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} profili"
    
    def get_videos_count(self):
        """Foydalanuvchining videolar soni"""
        return self.user.videos.count()
    
    def get_total_views(self):
        """Foydalanuvchining videolarining umumiy ko'rishlar soni"""
        return self.user.videos.aggregate(total=models.Sum('views_count'))['total'] or 0

