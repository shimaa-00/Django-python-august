from django import forms
from .models import Course
class CourseForm (forms.Form):
    name = forms.CharField()
    img = forms.FileField()
    has_certificate  = forms.CheckboxInput()
class CourseModelForm (forms.ModelForm):
    class Meta :
        model = Course
        fields = "__all__"