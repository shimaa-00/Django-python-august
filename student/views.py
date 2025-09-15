from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def handle_hi_request(request):
    print (request)
    response = HttpResponse ("<h1>say hi from student app </h1>")
    return response


def handle_hello(request):
    return HttpResponse("<p> hello request</p>")
def student_name (request , name ):
    return HttpResponse (f"<p> Student name is  {name} </p1>")
def student_id(request , id):
    return HttpResponse (f"<p> Student id is  {id} </p1>")


def student_name_html(request, name , age):
    return render(request , "student/index.html" ,context =  {"name" :name  , "age":age})

from .models import Student
def show_students(request):
    # select * from student_student # sql query 
    # students = Student.objects.all() # ORM
    # select * from student_student where gender == "m"
    students = Student.objects.filter (gender = "m")
    return render (request , "student/students.html" , {"students":students})