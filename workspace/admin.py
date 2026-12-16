from django.contrib import admin
from .models import Task, Profile, Category

# Register your models here.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display=('title', 'owner','priority', 'status', 'created_at')
    list_filter=('status', 'priority')
    search_fields=('title', 'description')
admin.site.register(Profile)
admin.site.register(Category)
