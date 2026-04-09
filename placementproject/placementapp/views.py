from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .forms import StudentForm
from .models import Student

def add_student(request: HttpRequest):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Student added successfully!")
    else:
        form = StudentForm()

    return render(request, 'add_student.html', {'form': form})


def list_amazon(request: HttpRequest):
    students = Student.objects.filter(company_name__iexact='Amazon')
    return render(request, 'amazon_students.html', {'students': students})