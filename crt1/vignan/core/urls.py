from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('student-create/', views.student_create, name='student_create'),
]