
from django.urls import path
from .views import *
urlpatterns = [
    # 127.0.0.1:port/student
    path ("" ,handle_hi_request , name = "handle_hi" ) , 
    # 127.0.0.1:port/hi
    path ("hi/" ,handle_hi_request ) ,
    # 127.0.0.1:port/hello
    path ("hello/" ,handle_hello ) , 
    path ("<int:id>/" ,student_id , name = "student_id" ) , 
    path ("<str:name>/" ,student_name , name = "student_name") , 
    path ("html/students" ,show_students , name = "students" ) , 
    path ("html/<str:name>/<int:age>" ,student_name_html , name = "student/name/age" ) , 
]
