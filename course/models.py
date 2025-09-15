from django.db import models

# Create your models here.
class Course (models.Model):
    # code = models.IntegerField(primary_key=True)
    code = models.AutoField(verbose_name="Course_code" , primary_key=True)
    name = models.CharField(max_length=50 , verbose_name= "Course_name")
    img = models.ImageField (upload_to="media/student/" )
    has_certificate = models.BooleanField (default=True)
    def __str__(self):
        return self.name