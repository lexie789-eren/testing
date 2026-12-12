from urllib.parse import urlencode

from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import AcademicTermChoice, GenderChoice, MajorChoice, Student


# --- Member 2: Create & Read Views ---
def student_list(request):
    queryset = Student.objects.all()

    q = (request.GET.get("q") or "").strip()
    major = (request.GET.get("major") or "").strip()
    gender = (request.GET.get("gender") or "").strip()
    term = (request.GET.get("term") or "").strip()

    if q:
        queryset = queryset.filter(
            Q(student_id__icontains=q) | Q(full_name__icontains=q)
        )

    valid_majors = {choice.value for choice in MajorChoice}
    if major in valid_majors:
        queryset = queryset.filter(major=major)
    else:
        major = ""

    valid_genders = {choice.value for choice in GenderChoice}
    if gender in valid_genders:
        queryset = queryset.filter(gender=gender)
    else:
        gender = ""

    valid_terms = {choice.value for choice in AcademicTermChoice}
    if term in valid_terms:
        queryset = queryset.filter(academic_term=term)
    else:
        term = ""

    paginator = Paginator(queryset, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    active_filters = {}
    if q:
        active_filters["q"] = q
    if major:
        active_filters["major"] = major
    if gender:
        active_filters["gender"] = gender
    if term:
        active_filters["term"] = term

    context = {
        "students": page_obj,
        "page_obj": page_obj,
        "total_count": paginator.count,
        "q": q,
        "selected_major": major,
        "selected_gender": gender,
        "selected_term": term,
        "major_choices": MajorChoice.choices,
        "gender_choices": GenderChoice.choices,
        "term_choices": AcademicTermChoice.choices,
        "query_string": urlencode(active_filters),
        "has_active_filters": bool(active_filters),
    }

    return render(request,"students/student_list.html",context)


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    context = {
        "student": student,
    }
    return render(request, "students/student_detail.html", context)


def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(
                request,
                f"Student '{student.full_name}' ({student.student_id}) was registered successfully.",
            )
            return redirect("students:student_list")
        messages.error(request, "Please fix the errors below before submitting.")
    else:
        form = StudentForm()

    context = {
        "form": form,
    }
    return render(request, "students/student_create.html", context)


# --- Member 3: Update & Delete Views ---
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            updated_student = form.save()
            messages.success(
                request,
                f"Student '{updated_student.full_name}' ({updated_student.student_id}) was updated successfully.",
            )
            return redirect("students:student_detail", pk=updated_student.pk)
        messages.error(request, "Please fix the errors below before saving changes.")
    else:
        form = StudentForm(instance=student)

    context = {
        "form": form,
        "student": student,
    }
    return render(request, "students/student_update.html", context)


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        student_label = f"{student.full_name} ({student.student_id})"
        student.delete()
        messages.success(request, f"Student '{student_label}' was deleted.")
        return redirect("students:student_list")

    context = {
        "student": student,
    }
    return render(request, "students/student_delete.html", context)

