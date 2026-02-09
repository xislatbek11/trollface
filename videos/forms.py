from django import forms
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.contrib.auth.models import User
from .models import Video, UserProfile


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')
        labels = {
            'username': 'Foydalanuvchi nomi',
            'password1': 'Parol',
            'password2': 'Parolni tasdiqlash',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget = forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Foydalanuvchi nomi',
            'autocomplete': 'username'
        })
        self.fields['password1'].widget = forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Parol',
            'autocomplete': 'new-password'
        })
        self.fields['password2'].widget = forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Parolni tasdiqlash',
            'autocomplete': 'new-password'
        })


class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ['title', 'description', 'video_file', 'video_url', 'thumbnail', 'artist', 'duration']
        labels = {
            'title': 'Video nomi',
            'description': 'Tavsif',
            'video_file': 'Video fayl',
            'video_url': 'Video URL (agar fayl yuklamasangiz)',
            'thumbnail': 'Rasm',
            'artist': 'Ijrochi',
            'duration': 'Davomiyligi',
        }
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Video nomini kiriting'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Video haqida ma\'lumot'
            }),
            'video_file': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'video/*'
            }),
            'video_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://youtube.com/... yoki boshqa URL'
            }),
            'thumbnail': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
            'artist': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ijrochi nomi'
            }),
            'duration': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masalan: 3:45'
            }),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        video_file = cleaned_data.get('video_file')
        video_url = cleaned_data.get('video_url')
        
        if not video_file and not video_url:
            raise forms.ValidationError('Video fayl yoki URL dan birini kiriting!')
        
        return cleaned_data


class UserProfileForm(forms.ModelForm):
    first_name = forms.CharField(max_length=30, required=False, label="Ism", widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Ism'
    }))
    last_name = forms.CharField(max_length=30, required=False, label="Familiya", widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Familiya'
    }))
    email = forms.EmailField(required=False, label="Email", widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Email manzil'
    }))
    
    class Meta:
        model = UserProfile
        fields = ['avatar', 'bio', 'location', 'website', 'phone', 'birth_date']
        labels = {
            'avatar': 'Profil rasmi',
            'bio': 'Bio',
            'location': 'Manzil',
            'website': 'Veb-sayt',
            'phone': 'Telefon',
            'birth_date': 'Tug\'ilgan sana',
        }
        widgets = {
            'avatar': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'O\'zingiz haqingizda yozing...'
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Shahar, Mamlakat'
            }),
            'website': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://example.com'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+998901234567'
            }),
            'birth_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['first_name'].initial = user.first_name
            self.fields['last_name'].initial = user.last_name
            self.fields['email'].initial = user.email


class PasswordChangeCustomForm(PasswordChangeForm):
    old_password = forms.CharField(
        label="Eski parol",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Eski parol'
        })
    )
    new_password1 = forms.CharField(
        label="Yangi parol",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Yangi parol'
        })
    )
    new_password2 = forms.CharField(
        label="Yangi parolni tasdiqlash",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Yangi parolni tasdiqlash'
        })
    )

