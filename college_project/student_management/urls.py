from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_student, name='add_student'),
    path('update/', views.update_student, name='update_student'),
    path('list/', views.list_students, name='list_students'),
]