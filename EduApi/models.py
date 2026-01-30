from django.db import models

# Create your models here.
class Course(models.Model):
    course_name = models.CharField(max_length=255,null=True)
    course_duration = models.CharField(max_length=255)
    course_fees = models.IntegerField()
    course_batch_size =  models.CharField(max_length=100, null=True)
    course_image = models.ImageField(upload_to='images', null=True,blank=True,default='default-1.jpg')
    course_featured = models.BooleanField(default=False, null=True,blank=True)

    def __str__(self):
        return self.course_name


class Student(models.Model):
    course_id = models.ForeignKey(Course,on_delete=models.CASCADE)
    Student_name = models.CharField(max_length=255)
    Dob = models.DateField()
    Address = models.CharField(max_length=100)
    Phone_no = models.BigIntegerField()
    Gender_choices = (('male','Male'),('female','Female'),('other','Other')) 
    gender = models.CharField(max_length=10,choices=Gender_choices)

    def __str__(self):
        return self.Student_name

class Teacher(models.Model):
    course_id = models.ForeignKey(Course,on_delete=models.CASCADE)
    Teacher_name = models.CharField(max_length=100)
    Phone_no = models.BigIntegerField(null=True)
    Hiring_date = models.DateField(null=True)
    Salary  = models.IntegerField(null=True)
    teacher_image = models.ImageField(upload_to='images', null=True,blank=True,default='default-1.jpg')

    def __str__(self):
        return self.Teacher_name

class Assignment(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE)
    topic = models.TextField(max_length=100)
    assignment = models.ImageField(upload_to='assign.pic',null=True,blank=True,default='default-1.jpg')
    
    def __str__(self):
        return self.topic



    
class Contact(models.Model):
    name = models.CharField(max_length=100,null=False,default='Unknown')
    email =models.EmailField(null=True)
    subject = models.CharField(max_length=200,null=True)
    message = models.TextField(null=True)

    def __str__(self):
        return self.name if self.name else "No Name"
    


class BookDemo(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField(blank=True, null=True)
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    