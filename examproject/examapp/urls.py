from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_student, name='add_student'),
    path('o_grade_students', views.list_ograde, name='list_ograde'),
]