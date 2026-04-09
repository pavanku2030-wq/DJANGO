from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_faculty, name='add_faculty'),
    path('cse_faculty/', views.list_cse_faculty, name='list_cse_faculty'),
]