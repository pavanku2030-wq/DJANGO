from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .forms import FacultyForm
from .models import Faculty

def add_faculty(request: HttpRequest):
    if request.method == 'POST':
        form = FacultyForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Faculty added successfully!")
    else:
        form = FacultyForm()
    return render(request, 'add_faculty.html', {'form': form})


def list_cse_faculty(request: HttpRequest):
    faculty = Faculty.objects.filter(
        branch__iexact='CSE',
        title__iexact='Professor'
    )
    return render(request, 'cse_faculty.html', {'faculty': faculty})