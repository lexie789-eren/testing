from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models


class GenderChoice(models.TextChoices):
    MALE = "Male", "Male"
    FEMALE = "Female", "Female"
    OTHER = "Other", "Other"


class MajorChoice(models.TextChoices):
    COMPUTER_SCIENCE = "Computer Science and Engineering", "Computer Science and Engineering"
    INFORMATION_TECHNOLOGY = "Information Technology", "Information Technology"
    SOFTWARE_ENGINEERING = "Software Engineering", "Software Engineering"
    INFORMATION_SYSTEMS = "Information Systems", "Information Systems"
    MANAGEMENT_INFORMATION_SYSTEMS = "Management Information Systems", "Management Information Systems"


class AcademicTermChoice(models.TextChoices):
    Y1_S1 = "Year 1 - Semester 1", "Year 1 - Semester 1"
    Y1_S2 = "Year 1 - Semester 2", "Year 1 - Semester 2"
    Y2_S1 = "Year 2 - Semester 1", "Year 2 - Semester 1"
    Y2_S2 = "Year 2 - Semester 2", "Year 2 - Semester 2"
    Y3_S1 = "Year 3 - Semester 1", "Year 3 - Semester 1"
    Y3_S2 = "Year 3 - Semester 2", "Year 3 - Semester 2"
    Y4_S1 = "Year 4 - Semester 1", "Year 4 - Semester 1"
    Y4_S2 = "Year 4 - Semester 2", "Year 4 - Semester 2"


student_id_validator = RegexValidator(
    regex=r"^[A-Za-z0-9_-]{3,20}$",
    message="Student ID must be 3-20 characters (letters, numbers, hyphens, or underscores only).",
)

phone_validator = RegexValidator(
    regex=r"^[0-9+\-\s()]{7,20}$",
    message="Enter a valid phone number (7-20 characters).",
)


class Student(models.Model):
    student_id = models.CharField(
        max_length=20,
        unique=True,
        validators=[student_id_validator],
    )
    full_name = models.CharField(max_length=120)
    gender = models.CharField(
        max_length=10,
        choices=GenderChoice.choices,
    )
    email = models.EmailField(
        max_length=150,
        unique=True,
    )
    phone = models.CharField(
        max_length=20,
        validators=[phone_validator],
    )
    major = models.CharField(
        max_length=50,
        choices=MajorChoice.choices,
    )
    academic_term = models.CharField(
        max_length=30,
        choices=AcademicTermChoice.choices,
        default=AcademicTermChoice.Y1_S1,
    )
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "student_id"]

    def clean(self):
        super().clean()
        if self.student_id:
            self.student_id = self.student_id.strip().upper()
        if self.full_name:
            self.full_name = " ".join(self.full_name.strip().split())
        if self.email:
            self.email = self.email.strip().lower()
        if self.phone:
            self.phone = self.phone.strip()
        if self.address:
            self.address = self.address.strip()

        if self.full_name and len(self.full_name) < 2:
            raise ValidationError({"full_name": "Full name must be at least 2 characters long."})

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student_id} - {self.full_name}"