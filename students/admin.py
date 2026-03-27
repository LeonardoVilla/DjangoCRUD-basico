from django.contrib import admin
from students.models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
	list_display = ('name', 'enrollment', 'email', 'active', 'created_at')
	list_filter = ('active', 'created_at')
	search_fields = ('name', 'enrollment', 'email')
