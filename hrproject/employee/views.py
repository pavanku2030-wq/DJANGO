from django.shortcuts import render, redirect
from django.http import HttpRequest
from .models import Employee
from .forms import EmployeeForm

def add_employee(request: HttpRequest):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(request, 'add_employee.html', {'form': form})


def employee_list(request: HttpRequest):
    employees = Employee.objects.filter(salary__gt=50000)
    return render(request, 'employee_list.html', {'employees': employees})