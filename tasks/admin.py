from django.contrib import admin
from .models import Task

# Register your models here.

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'due_date', 'priority', 'status')
    list_filter = ('priority', 'status', 'created_date')
    search_fields = ('title', 'description')
    ordering = ('-created_date',)
