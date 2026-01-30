from django.conf.urls.static import static
from Edu import settings
from EduApi import views
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet,TeacherViewSet


router = DefaultRouter()
router.register('course',CourseViewSet)
router.register('teacher',TeacherViewSet)

urlpatterns= [
    path ('Api',include(router.urls)),
    path('',views.indexpage,name='home'),
    path('about',views.AboutUs,name='about'),
    path('course',views.Courses,name='course'),
    path('contact',views.Contact_us,name='contact'),
    path('demo', views.book_demo, name='book_demo'),
    path('signup',views.Signup,name='signup'),
    path('login',views.Login,name='login'),

] + static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)