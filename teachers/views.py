from django.shortcuts import render
from .models import Teacher
from django.contrib.auth.decorators import login_required


@login_required
def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, "teachers/teacher_list.html", {"teachers": teachers})