from django.urls import path
from .views import home, student_list, student_detail, about

urlpatterns = [
    path('', home, name='home'),
    path('students/', student_list, name='student_list'),
    path('students/<int:id>/', student_detail, name='student_detail'),
    path('about/', about, name='about'),
]