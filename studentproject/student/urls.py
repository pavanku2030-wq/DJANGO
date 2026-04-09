from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_student, name='add_student'),
    path('students/', views.view_students, name='students'),
    path('delete_unpaid/', views.delete_unpaid_students, name='delete_unpaid'),
]