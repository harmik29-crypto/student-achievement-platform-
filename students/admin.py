from django.contrib import admin
from .models import Category, Student, Achievement

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'register_number', 'course', 'department', 'status')
    list_filter = ('course', 'department', 'status')
    search_fields = ('name', 'register_number', 'email')

@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'student', 'category', 'date', 'status')
    list_filter = ('status', 'category', 'date')
    search_fields = ('title', 'student__name', 'description')
    actions = ['approve_achievements', 'reject_achievements']

    def approve_achievements(self, request, queryset):
        queryset.update(status='Approved')
    approve_achievements.short_description = "Mark selected achievements as Approved"

    def reject_achievements(self, request, queryset):
        queryset.update(status='Rejected')
    reject_achievements.short_description = "Mark selected achievements as Rejected"
