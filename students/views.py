from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from .forms import StudentForm
from .models import Student
from django.contrib.auth.decorators import login_required

@login_required
def student_list(request):
    query = request.GET.get("q", "").strip()
    students = Student.objects.all()
    if query:
        students = students.filter(
            Q(first_name__icontains=query) | Q(last_name__icontains=query)
        )
    context = {"students": students, "query": query}
    return render(request, "students/student_list.html", context)

@login_required
def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    context = {"student": student}
    return render(request, "students/student_detail.html", context)

@login_required
def students_by_class(request, classe):
    students = Student.objects.filter(classe=classe)
    context = {"students": students}
    return render(request, "students/student_list.html", context)

@login_required
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"{student} a été inscrit(e).")

            return redirect("students:detail", id=student.id)
    else:
        form = StudentForm()
    context = {"form": form, "title": "Inscrire un étudiant"}
    return render(request, "students/student_form.html", context)

@login_required
def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"{student} a été mis(e) à jour.")
            return redirect("students:detail", id=student.id)
    else:
        form = StudentForm(instance=student)
    context = {"form": form, "title": "Modifier un étudiant"}
    return render(request, "students/student_form.html", context)

@login_required
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.delete()
        messages.success(request, f"{student} a été supprimé(e).")
        return redirect("students:list")
    context = {"student": student}
    return render(request, "students/student_confirm_delete.html", context)