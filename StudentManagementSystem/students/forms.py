from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "student_id",
            "full_name",
            "gender",
            "email",
            "phone",
            "major",
            "academic_term",
            "address",
        ]
        widgets = {
            "student_id": forms.TextInput(attrs={"placeholder": "Enter student ID"}),
            "full_name": forms.TextInput(attrs={"placeholder": "Enter full name"}),
            "gender": forms.Select(),
            "email": forms.EmailInput(attrs={"placeholder": "student@gmail.com"}),
            "phone": forms.TextInput(attrs={"placeholder": "Enter phone number"}),
            "major": forms.Select(),
            "academic_term": forms.Select(),
            "address": forms.Textarea(attrs={"rows": 3, "placeholder": "Enter address"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            css_class = "form-select" if isinstance(field.widget, forms.Select) else "form-control"
            if self.is_bound and self.errors.get(field_name):
                css_class += " is-invalid"
            existing_class = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = f"{existing_class} {css_class}".strip()

    def clean_student_id(self):
        student_id = (self.cleaned_data.get("student_id") or "").strip().upper()
        if not student_id:
            raise forms.ValidationError("Student ID is required.")

        queryset = Student.objects.filter(student_id__iexact=student_id)
        if self.instance and self.instance.pk:
            queryset = queryset.exclude(pk=self.instance.pk)
        if queryset.exists():
            raise forms.ValidationError("A student with this Student ID already exists.")
        return student_id

    def clean_email(self):
        email = (self.cleaned_data.get("email") or "").strip().lower()
        if not email:
            raise forms.ValidationError("Email address is required.")

        queryset = Student.objects.filter(email__iexact=email)
        if self.instance and self.instance.pk:
            queryset = queryset.exclude(pk=self.instance.pk)
        if queryset.exists():
            raise forms.ValidationError("A student with this email address already exists.")
        return email

    def clean_full_name(self):
        full_name = " ".join((self.cleaned_data.get("full_name") or "").strip().split())
        if len(full_name) < 2:
            raise forms.ValidationError("Full name must be at least 2 characters long.")
        return full_name


   