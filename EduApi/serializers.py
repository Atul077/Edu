from rest_framework import serializers
from EduApi.models import Course,Teacher



class CourseApi(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"


class TeacherApi(serializers.ModelSerializer):
    class Meta:
        model = Teacher 
        fields = '__all__'