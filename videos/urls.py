from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('video/<int:pk>/', views.video_detail, name='video_detail'),
    path('download/<int:pk>/', views.download_video, name='download_video'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # User videos
    path('add-video/', views.add_video, name='add_video'),
    path('my-videos/', views.my_videos, name='my_videos'),
    path('edit-video/<int:pk>/', views.edit_video, name='edit_video'),
    path('delete-video/<int:pk>/', views.delete_video, name='delete_video'),
    
    # Profile
    path('profile/', views.profile, name='profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('change-password/', views.change_password, name='change_password'),
]

