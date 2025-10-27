from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(User),
admin.site.register(Category)

# class CourseModel(admin.ModelAdmin):
#     exclude=["owner"]

admin.site.register(Courses)

class ModuleModel(admin.ModelAdmin):
    exclude=["order"]

admin.site.register(Module,ModuleModel)

class LessonModel(admin.ModelAdmin):
    exclude=["order"]
admin.site.register(Lesson,LessonModel)