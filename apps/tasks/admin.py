from django.contrib import admin
from .models import Task, Project, TaskType, TaskCategory

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_by', 'created_at']

@admin.register(TaskType)
class TaskTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_by']

@admin.register(TaskCategory)
class TaskCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_by']

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'project', 'task_type', 'category', 'status', 'priority', 'created_by']
    list_filter = ['status', 'priority', 'project', 'task_type', 'category']