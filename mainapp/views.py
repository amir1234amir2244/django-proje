from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .models import Project
from .forms import ProjectForm, ContactForm, SignUpForm, LoginForm
import os

def index(request):
    return render(request, "mainapp/index.html", {
        "user_logged_in": request.user.is_authenticated,
    })

def about(request):
    return render(request, "mainapp/about.html")

def courses(request):
    return render(request, "mainapp/courses.html")

def projects(request):
    approved_projects = Project.objects.filter(status='approved').order_by('-created_at')
    return render(request, "mainapp/projects.html", {'projects': approved_projects})

def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)

    tech_list = project.technologies.split(",") if project.technologies else []

    gallery_images = [
        project.gallery_image_1 if project.gallery_image_1 else None,
        project.gallery_image_2 if project.gallery_image_2 else None,
        project.gallery_image_3 if project.gallery_image_3 else None
    ]
    gallery_images = [img for img in gallery_images if img]

    source_code_text = ""
    if project.source_code:
        try:
            # بررسی وجود فایل
            if os.path.exists(project.source_code.path):
                with open(project.source_code.path, "r", encoding="utf-8") as f:
                    source_code_text = f.read()
        except Exception as e:
            source_code_text = f"خطا در خواندن سورس کد: {e}"

    return render(request, "mainapp/project_detail.html", {
        'project': project,
        'tech_list': tech_list,
        'gallery_images': gallery_images,
        'source_code_text': source_code_text,
    })

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "mainapp/contact.html", {
                'form': ContactForm(),
                'success': True
            })
    else:
        form = ContactForm()
    return render(request, "mainapp/contact.html", {'form': form})

@login_required
def my_projects(request):
    user_projects = Project.objects.filter(owner=request.user).order_by('-created_at')
    return render(request, "mainapp/my_projects.html", {'projects': user_projects})

@login_required
def add_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.status = 'pending'
            project.save()
            return redirect('my_projects')
    else:
        form = ProjectForm()
    return render(request, "mainapp/add_project.html", {'form': form})

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = SignUpForm()
    return render(request, "mainapp/login_signup.html", {'form': form, 'form_type': 'signup'})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = LoginForm()
    return render(request, "mainapp/login_signup.html", {'form': form, 'form_type': 'login'})
