from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'phone', 'course', 'created_at']
    list_filter = ['course']
    search_fields = ['name', 'email', 'phone']
    readonly_fields = ['created_at']