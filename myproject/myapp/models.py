from django.db import models

# Create your models here.


class Course(models.Model):
    course_name=models.CharField(max_length=50)
    course_code=models.IntegerField()
    duration=models.IntegerField()
    status=models.CharField(max_length=20,default='active')

    def __str__(self):
        return self.course_name


class Student(models.Model):
    Course_id=models.ForeignKey(Course,on_delete=models.CASCADE)
    roll_no=models.IntegerField()
    student_name=models.CharField(max_length=50,null=True)
    email=models.EmailField()
    status=models.CharField(max_length=20,default='active')


    def __str__(self):
        return self.student_name