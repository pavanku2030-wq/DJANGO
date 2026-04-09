from django.shortcuts import render, redirect
from django.http import HttpRequest
from .forms import ExamFeeForm
from .models import ExamFee

def add_student(request: HttpRequest):
    if request.method == 'POST':
        form = ExamFeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('students')
    else:
        form = ExamFeeForm()

    return render(request, 'add_student.html', {'form': form})


def view_students(request: HttpRequest):
    students = ExamFee.objects.all()
    return render(request, 'students.html', {'students': students})


def delete_unpaid_students(request: HttpRequest):
    deleted_students = ExamFee.objects.filter(exam_fee_status=False)
    deleted_list = list(deleted_students)
    deleted_students.delete()

    return render(request, 'delete.html', {'deleted_students': deleted_list})