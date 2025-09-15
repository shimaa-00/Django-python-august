
from django.urls import path , include
from .views import *
urlpatterns = [
    path ("view_course/" ,view_course ) , 
    path ("html/" ,course_html ) , 
    path ("all" ,list_courses , name = "all_courses" ) , 
    path ("show/<code>" , course_details , name= "course_details"),
    path ("delete/<code>" , course_delete , name= "course_delete"),
    path ("update/<code>" , course_update , name= "course_update"),
    path ("create/" , create_course , name= "create_course"),

]
