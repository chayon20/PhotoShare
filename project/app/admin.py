from django.contrib import admin

from app.models import Course, Department, Profile, Student

# Register your models here.
admin.site.register(Student)
admin.site.register(Department)
admin.site.register(Profile)
admin.site.register(Course)
