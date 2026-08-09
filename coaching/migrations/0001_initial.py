import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Student',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('student_name', models.CharField(max_length=150, verbose_name='Student Name')),
                ('parent_name', models.CharField(max_length=150, verbose_name="Parent's Name")),
                ('roll_number', models.CharField(max_length=50, unique=True, verbose_name='Roll Number')),
                ('mobile_number', models.CharField(max_length=10, validators=[django.core.validators.RegexValidator(message='Mobile number must be a valid 10-digit Indian mobile number.', regex='^[6-9]\\d{9}$')], verbose_name='Mobile Number')),
                ('email', models.EmailField(max_length=254, verbose_name='Email')),
                ('student_class', models.CharField(choices=[('1', 'Class 1'), ('2', 'Class 2'), ('3', 'Class 3'), ('4', 'Class 4'), ('5', 'Class 5'), ('6', 'Class 6'), ('7', 'Class 7'), ('8', 'Class 8')], max_length=2, verbose_name='Class')),
                ('mode', models.CharField(choices=[('Online', 'Online'), ('Offline', 'Offline')], max_length=10, verbose_name='Mode')),
                ('address', models.TextField(verbose_name='Address')),
                ('date_of_birth', models.DateField(verbose_name='Date of Birth')),
                ('gender', models.CharField(choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')], max_length=10, verbose_name='Gender')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'verbose_name': 'Student',
                'verbose_name_plural': 'Students',
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='StudyMaterial',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('student_class', models.CharField(choices=[('1', 'Class 1'), ('2', 'Class 2'), ('3', 'Class 3'), ('4', 'Class 4'), ('5', 'Class 5'), ('6', 'Class 6'), ('7', 'Class 7'), ('8', 'Class 8')], max_length=2, verbose_name='Class')),
                ('chapter_number', models.PositiveIntegerField(default=1)),
                ('chapter_title', models.CharField(max_length=200, verbose_name='Chapter Title')),
                ('notes', models.TextField(blank=True, help_text='Mathematics notes / summary for this chapter.')),
                ('pdf_file', models.FileField(blank=True, help_text='Upload chapter notes/worksheet as a PDF.', null=True, upload_to='study_materials/pdfs/')),
                ('video_url', models.URLField(blank=True, help_text='YouTube or other video link (placeholder allowed).')),
                ('practice_questions', models.TextField(blank=True, help_text='Enter each practice question on a new line.')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'verbose_name': 'Study Material',
                'verbose_name_plural': 'Study Materials',
                'ordering': ['student_class', 'chapter_number'],
            },
        ),
    ]
