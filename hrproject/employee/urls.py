from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_employee, name='add_employee'),
    path('employees/', views.employee_list, name='employee_list'),
]