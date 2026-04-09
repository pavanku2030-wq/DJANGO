from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = "__all__"


class StudentUpdateForm(forms.Form):
    usn = forms.CharField(max_length=10)
    grade = forms.CharField(max_length=2)