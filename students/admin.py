from django.contrib import admin
from .models import Student
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'course', 'year_level')
    search_fields = ('name',)
    list_filter = ('course', 'year_level')
