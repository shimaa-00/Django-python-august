from django.db import models
from course.models import Course
# Create your models here.
class Student (models.Model) :
    name = models.CharField (max_length= 50 ) # varchar (50)
    gender = models.CharField (max_length=5 , choices= [("f" , "female") , ("m" , "male")]) 
    age = models.IntegerField(default=18 , blank=True)
    date_of_birth = models.DateField()
    succeeded_or_not = models.BooleanField(default= True)
    student_courses = models.ManyToManyField(to =Course)
    def __str__(self):
        return self.name


