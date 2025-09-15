from django.shortcuts import render , redirect
from django.http import HttpResponse

from .models import Course 
# Create your views here.
def view_course(request):
    return HttpResponse("view Course from Course app")
def course_html (request):
    return render (request , "course/index.html" )

def list_courses (request):
    courses = Course.objects.all()
    return render (request , 'course/courses.html' , {"courses":courses})
def course_details (request , code ):
    try :
        course = Course.objects.get(pk = code ) 
    except :
        return render(request , "course/page404.html")
    return render (request , "course/course_details.html" , {"course":course})
def course_delete (request, code ):
    try :
        course = Course.objects.get(pk = code ) 
        course.delete ()
    except :
        return render(request , "course/page404.html")
    return list_courses(request)
def course_update (request , code ):
    pass
from .forms import CourseForm
from .forms import CourseModelForm
def create_course (request):
    if request.method == "GET":
        # form = CourseModelForm()
        return render (request , 'course/create.html' )
    elif request.method == "POST":
        # obj = CourseModelForm(request.POST)
        # if obj.is_valid():
        #     obj.save()
       name =  request.POST["course_name"]
       has_certificate = request.POST["course_certificate"]
       img = request.FILES["course_img"]
       print (img)
    if name.isalpha() and len (name)>=3:
        if has_certificate == "on":
            new_course = Course(name= name , has_certificate=True , img = img )
        else :
            new_course = Course(name= name , has_certificate=False , img = img )
        new_course.save()
    return redirect("all_courses")