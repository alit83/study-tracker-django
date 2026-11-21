from django.contrib import admin
from .models import Study , Subject
# Register your models here.


class StudyAdmin(admin.ModelAdmin):
    list_display = ["id", "subject","ended_date","started_date"]




class SubjectAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]

admin.site.register(Study, StudyAdmin)
admin.site.register(Subject, SubjectAdmin)