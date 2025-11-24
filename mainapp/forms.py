from django import forms
from .models import ContactMessage
from .models import Project
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'نام شما'}),
            'email': forms.EmailInput(attrs={'placeholder': 'ایمیل شما'}),
            'message': forms.Textarea(attrs={'placeholder': 'پیام شما...'}),
        }

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            'title', 'short_description', 'description', 'technologies',
            'cover_image', 'gallery_image_1', 'gallery_image_2', 'gallery_image_3',
            'live_link', 'github_link', 'source_code'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'عنوان پروژه'}),
            'short_description': forms.Textarea(attrs={'class': 'form-input', 'placeholder': 'توضیح کوتاه پروژه', 'rows': 2}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'placeholder': 'توضیح کامل پروژه', 'rows': 5}),
            'technologies': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'تکنولوژی‌ها (با کاما جدا کنید)'}),
            'live_link': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'لینک سایت یا پروژه'}),
            'github_link': forms.URLInput(attrs={'class': 'form-input', 'placeholder': 'لینک GitHub'}),
            'cover_image': forms.ClearableFileInput(attrs={'class': 'form-input file-input'}),
            'gallery_image_1': forms.ClearableFileInput(attrs={'class': 'form-input file-input'}),
            'gallery_image_2': forms.ClearableFileInput(attrs={'class': 'form-input file-input'}),
            'gallery_image_3': forms.ClearableFileInput(attrs={'class': 'form-input file-input'}),
            'source_code': forms.ClearableFileInput(attrs={'class': 'form-input file-input', 'placeholder': 'سورس پروژه'}),
        }

class SignUpForm(UserCreationForm):
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-input',
        'placeholder': 'ایمیل'
    }))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'نام کاربری'}),
            'password1': forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'رمز عبور'}),
            'password2': forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'تکرار رمز عبور'}),
        }

class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-input',
        'placeholder': 'نام کاربری'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-input',
        'placeholder': 'رمز عبور'
    }))
