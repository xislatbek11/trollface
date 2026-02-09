from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, FileResponse, Http404
from django.db.models import Q, Sum
from django.contrib.auth import login, authenticate, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import Video, UserProfile
from .forms import VideoForm, CustomUserCreationForm, UserProfileForm, PasswordChangeCustomForm
import requests
import os


def home(request):
    # Agar foydalanuvchi kirilmagan bo'lsa, registratsiya sahifasiga yo'naltirish
    if not request.user.is_authenticated:
        return redirect('register')
    
    videos = Video.objects.all()
    query = request.GET.get('q', '')
    
    if query:
        videos = videos.filter(
            Q(title__icontains=query) |
            Q(artist__icontains=query) |
            Q(description__icontains=query)
        )
    
    context = {
        'videos': videos,
        'query': query,
        'user': request.user,
    }
    return render(request, 'videos/home.html', context)


def video_detail(request, pk):
    video = get_object_or_404(Video, pk=pk)
    video.views_count += 1
    video.save()
    
    # Video fayl yoki URL ni tekshirish
    embed_url = None
    if video.video_url:
        # YouTube URL ni embed formatiga o'tkazish
        if 'youtube.com/watch' in video.video_url:
            video_id = video.video_url.split('v=')[1].split('&')[0]
            embed_url = f'https://www.youtube.com/embed/{video_id}'
        elif 'youtu.be' in video.video_url:
            video_id = video.video_url.split('/')[-1].split('?')[0]
            embed_url = f'https://www.youtube.com/embed/{video_id}'
        else:
            embed_url = video.video_url
    
    context = {
        'video': video,
        'embed_url': embed_url,
    }
    return render(request, 'videos/video_detail.html', context)


def download_video(request, pk):
    video = get_object_or_404(Video, pk=pk)
    
    # Video fayl bor bo'lsa, uni yuklab olish
    if video.video_file:
        try:
            response = FileResponse(
                video.video_file.open('rb'),
                content_type='video/mp4',
                as_attachment=True,
                filename=video.video_file.name.split('/')[-1]
            )
            return response
        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': str(e)
            })
    
    # Video URL bo'lsa
    elif video.video_url:
        return JsonResponse({
            'success': True,
            'url': video.video_url,
            'message': 'Video yuklab olish uchun tayyor'
        })
    else:
        return JsonResponse({
            'success': False,
            'message': 'Video topilmadi'
        })


def register(request):
    # Agar foydalanuvchi allaqachon kirgan bo'lsa, bosh sahifaga yo'naltirish
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Hisob yaratildi, {username}! Xush kelibsiz!')
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'videos/register.html', {'form': form})


def user_login(request):
    # Agar foydalanuvchi allaqachon kirgan bo'lsa, bosh sahifaga yo'naltirish
    if request.user.is_authenticated:
        messages.info(request, 'Siz allaqachon tizimga kirgansiz!')
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Xush kelibsiz, {username}!')
            return redirect('home')
        else:
            messages.error(request, 'Login yoki parol noto\'g\'ri!')
    return render(request, 'videos/login.html')


@login_required
def add_video(request):
    if request.method == 'POST':
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            video = form.save(commit=False)
            video.user = request.user
            video.save()
            messages.success(request, 'Video muvaffaqiyatli qo\'shildi!')
            return redirect('my_videos')
    else:
        form = VideoForm()
    return render(request, 'videos/add_video.html', {'form': form})


@login_required
def my_videos(request):
    videos = Video.objects.filter(user=request.user)
    context = {
        'videos': videos,
        'user': request.user,
    }
    return render(request, 'videos/my_videos.html', context)


@login_required
def edit_video(request, pk):
    video = get_object_or_404(Video, pk=pk, user=request.user)
    if request.method == 'POST':
        form = VideoForm(request.POST, request.FILES, instance=video)
        if form.is_valid():
            form.save()
            messages.success(request, 'Video muvaffaqiyatli yangilandi!')
            return redirect('my_videos')
    else:
        form = VideoForm(instance=video)
    return render(request, 'videos/edit_video.html', {'form': form, 'video': video})


@login_required
def delete_video(request, pk):
    video = get_object_or_404(Video, pk=pk, user=request.user)
    if request.method == 'POST':
        video.delete()
        messages.success(request, 'Video o\'chirildi!')
        return redirect('my_videos')
    return render(request, 'videos/delete_video.html', {'video': video})


@login_required
def profile(request):
    """Profil ko'rish sahifasi"""
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    videos_count = request.user.videos.count()
    total_views = request.user.videos.aggregate(total=Sum('views_count'))['total'] or 0
    recent_videos = request.user.videos.all()[:5]
    
    context = {
        'profile': profile,
        'videos_count': videos_count,
        'total_views': total_views,
        'recent_videos': recent_videos,
    }
    return render(request, 'videos/profile.html', context)


@login_required
def edit_profile(request):
    """Profil tahrirlash sahifasi"""
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile, user=request.user)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            
            # User model maydonlarini yangilash
            user = request.user
            user.first_name = form.cleaned_data.get('first_name', '')
            user.last_name = form.cleaned_data.get('last_name', '')
            user.email = form.cleaned_data.get('email', '')
            user.save()
            
            messages.success(request, 'Profil muvaffaqiyatli yangilandi!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=profile, user=request.user)
    
    return render(request, 'videos/edit_profile.html', {'form': form, 'profile': profile})


@login_required
def change_password(request):
    """Parol o'zgartirish sahifasi"""
    if request.method == 'POST':
        form = PasswordChangeCustomForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Parol muvaffaqiyatli o\'zgartirildi!')
            return redirect('profile')
        else:
            messages.error(request, 'Xatolik yuz berdi. Iltimos, qayta urinib ko\'ring.')
    else:
        form = PasswordChangeCustomForm(request.user)
    
    return render(request, 'videos/change_password.html', {'form': form})

