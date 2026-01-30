from django.shortcuts import render, redirect
from django.urls import reverse 
from .models import Course, Teacher,Contact,BookDemo
from django.contrib import messages
from django_filters.rest_framework import DjangoFilterBackend
from django.views.generic import CreateView
from EduApi.serializers import CourseApi, TeacherApi
from rest_framework import viewsets,filters 
from rest_framework.views import APIView
# Create your views here.
def indexpage(request):
    course_display = Course.objects.filter(course_featured=True) 
    # featured_course = Course.objects.filter(course_featured=True)
    # teacher_display =  Teacher.objects.all() # for all the teacher 
    teacher_display = Teacher.objects.all()[:4] # use the filter upto 4 teachers 
    return render(request,'index.html',{'courses':course_display,'teachers':teacher_display})


def AboutUs(request):
    teacher  = Teacher.objects.all()[:4]
    return render(request,'about.html',{'teachers':teacher})

def Courses(request):
    course_list = Course.objects.all()
    sdata = Course.objects.filter(course_fees__lte=8000)
    featured_course = Course.objects.filter(course_featured=True)
    return render(request,'course.html',{'courses':course_list,'sdata':sdata,'fdata':featured_course})

def teacher(request):
    teacherdata = Teacher.objects.all()[:4]
    return render(request,'about.html',{'teacher':teacherdata})

def Contact_us(request):
    if request.method =='POST':
        myformdata = request.POST
        name = myformdata.get("name")
        email = myformdata.get("email")
        subject = myformdata.get("subject")
        message = myformdata.get("message")
        contactobj = Contact()
        contactobj.name = name
        contactobj.email = email
        contactobj.subject = subject
        contactobj.message = message
        contactobj.save()
        messages.success(request,"Thanks for Contacting Us")
        return render(request,'contact.html')
    else:
        return render(request,'contact.html')

    
def book_demo(request):
    if request.method =='POST':
        myformdata = request.POST
        name = myformdata.get("name")
        email = myformdata.get("email")
        phone = myformdata.get("phone")
        message = myformdata.get("message")
        bookDemoobj = BookDemo()
        bookDemoobj.name = name
        bookDemoobj.email = email
        bookDemoobj.phone  = phone
        bookDemoobj.message = message
        bookDemoobj.save()
        messages.success(request,"Your Demo Class is Booked Now  ")
        return render (request,"demo.html")
    else:
        return render(request,'demo.html')

def Signup(request):
    return render (request,'signup.html')

def Login(request):
    return render(request,'login.html')

class CourseViewSet(viewsets.ModelViewSet):
        queryset = Course.objects.all()
        serializer_class = CourseApi
        filter_backends = [DjangoFilterBackend, filters.OrderingFilter]


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherApi
    filter_backends = [DjangoFilterBackend,filters.OrderingFilter]
