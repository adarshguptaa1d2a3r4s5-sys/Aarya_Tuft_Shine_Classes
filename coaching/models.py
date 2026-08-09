from django.core.validators import RegexValidator
from django.db import models


CLASS_CHOICES = [
    ('1', 'Class 1'),
    ('2', 'Class 2'),
    ('3', 'Class 3'),
    ('4', 'Class 4'),
    ('5', 'Class 5'),
    ('6', 'Class 6'),
    ('7', 'Class 7'),
    ('8', 'Class 8'),
]

MODE_CHOICES = [
    ('Online', 'Online'),
    ('Offline', 'Offline'),
]

GENDER_CHOICES = [
    ('Male', 'Male'),
    ('Female', 'Female'),
    ('Other', 'Other'),
]

mobile_regex = RegexValidator(
    regex=r'^[6-9]\d{9}$',
    message="Mobile number must be a valid 10-digit Indian mobile number."
)


class Student(models.Model):
    """Stores admission details submitted through the Admission Form."""

    student_name = models.CharField(max_length=150, verbose_name="Student Name")
    parent_name = models.CharField(max_length=150, verbose_name="Parent's Name")
    roll_number = models.CharField(max_length=50, unique=True, verbose_name="Roll Number")
    mobile_number = models.CharField(
        max_length=10, validators=[mobile_regex], verbose_name="Mobile Number"
    )
    email = models.EmailField(verbose_name="Email")
    student_class = models.CharField(
        max_length=2, choices=CLASS_CHOICES, verbose_name="Class"
    )
    mode = models.CharField(max_length=10, choices=MODE_CHOICES, verbose_name="Mode")
    address = models.TextField(verbose_name="Address")
    date_of_birth = models.DateField(verbose_name="Date of Birth")
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, verbose_name="Gender")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Student"
        verbose_name_plural = "Students"

    def __str__(self):
        return f"{self.student_name} (Roll No: {self.roll_number}, Class {self.student_class})"

    @property
    def class_display(self):
        return f"Class {self.student_class}"


class StudyMaterial(models.Model):
    """
    Study material (notes, chapters, PDFs, video links, practice questions)
    manageable from the Django Admin, organized per class and chapter.
    """

    student_class = models.CharField(
        max_length=2, choices=CLASS_CHOICES, verbose_name="Class"
    )
    chapter_number = models.PositiveIntegerField(default=1)
    chapter_title = models.CharField(max_length=200, verbose_name="Chapter Title")
    notes = models.TextField(
        blank=True, help_text="Mathematics notes / summary for this chapter."
    )
    pdf_file = models.FileField(
        upload_to='study_materials/pdfs/', blank=True, null=True,
        help_text="Upload chapter notes/worksheet as a PDF."
    )
    video_url = models.URLField(
        blank=True, help_text="YouTube or other video link (placeholder allowed)."
    )
    practice_questions = models.TextField(
        blank=True, help_text="Enter each practice question on a new line."
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['student_class', 'chapter_number']
        verbose_name = "Study Material"
        verbose_name_plural = "Study Materials"

    def __str__(self):
        return f"Class {self.student_class} - Ch {self.chapter_number}: {self.chapter_title}"

    def practice_questions_list(self):
        return [q.strip() for q in self.practice_questions.splitlines() if q.strip()]
