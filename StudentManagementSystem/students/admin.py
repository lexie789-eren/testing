from django.contrib import admin

from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "student_id",
        "full_name",
        "gender",
        "email",
        "phone",
        "major",
        "academic_term",
        "created_at",
    )
    list_filter = ("major", "gender", "academic_term")
    search_fields = ("student_id", "full_name", "email", "phone")
    ordering = ("-created_at",)
    readonly_fields = ("created_at",)