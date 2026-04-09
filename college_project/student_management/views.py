from django.shortcuts import render
from django.http import HttpResponse
from .forms import StudentForm, StudentUpdateForm
from .models import Student


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'add_student.html', {
                'form': StudentForm(),
                'success': "Student added successfully!"
            })
    else:
        form = StudentForm()

    return render(request, 'add_student.html', {'form': form})


def update_student(request):
    if request.method == 'POST':
        form = StudentUpdateForm(request.POST)
        if form.is_valid():
            usn = form.cleaned_data['usn']
            grade = form.cleaned_data['grade']

            try:
                student = Student.objects.get(usn=usn)
                student.grade = grade
                student.save()
                return render(request, 'update_student.html', {
                    'form': StudentUpdateForm(),
                    'success': "Student grade updated successfully!"
                })
            except Student.DoesNotExist:
                return render(request, 'update_student.html', {
                    'form': form,
                    'error': "Student not found!"
                })
    else:
        form = StudentUpdateForm()

    return render(request, 'update_student.html', {'form': form})


def list_students(request):
    students = Student.objects.all()
    return render(request, 'list_students.html', {'students': students})