from django.contrib import admin
from .models import Project, ContactMessage

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('title', 'owner__username', 'technologies')
    ordering = ('-created_at',)

    # عملیات دسته‌ای برای تایید یا رد پروژه‌ها
    actions = ['approve_projects', 'reject_projects']

    def approve_projects(self, request, queryset):
        queryset.update(status='approved')
    approve_projects.short_description = "تایید پروژه‌های انتخاب شده"

    def reject_projects(self, request, queryset):
        queryset.update(status='rejected')
    reject_projects.short_description = "رد پروژه‌های انتخاب شده"


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'message')
    ordering = ('-created_at',)
