from django.db import models
from django.urls import reverse

from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

class Project(models.Model):
    STATUS_CHOICES = [
        ('pending', 'در انتظار تایید'),
        ('approved', 'تایید شده'),
        ('rejected', 'رد شده'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects', null=True, blank=True)
    title = models.CharField(max_length=200)
    short_description = models.TextField(default="توضیح کوتاه ندارد")
    description = models.TextField(default="توضیح ندارد")
    technologies = models.CharField(max_length=200, blank=True)

    cover_image = models.ImageField(upload_to='projects/covers/', blank=True, null=True)
    gallery_image_1 = models.ImageField(upload_to='projects/gallery/', blank=True, null=True)
    gallery_image_2 = models.ImageField(upload_to='projects/gallery/', blank=True, null=True)
    gallery_image_3 = models.ImageField(upload_to='projects/gallery/', blank=True, null=True)

    live_link = models.URLField(blank=True, null=True)
    github_link = models.URLField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    # اضافه کردن فیلد جدید برای سورس کد
    source_code = models.FileField(upload_to='projects/sources/', blank=True, null=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('project_detail', args=[str(self.id)])

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)  # زمان ارسال

    def __str__(self):
        return f"{self.name} - {self.email}"
