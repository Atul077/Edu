from django.contrib import admin
from EduApi.models import Course,Student,Teacher,Contact,Assignment,BookDemo
# Register your models here.
admin.site.register(Course)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['Student_name','Phone_no','Address']

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display =['Teacher_name','Phone_no','Hiring_date']

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display =[ 'assignment']


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display =['name','message']

@admin.register(BookDemo)
class BookDemoAdmin(admin.ModelAdmin):
    list_display = ['name','message', 'phone', 'date_created']