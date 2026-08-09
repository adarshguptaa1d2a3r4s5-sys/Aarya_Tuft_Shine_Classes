from django import forms
from .models import Student


class StudentAdmissionForm(forms.ModelForm):
    """Admission form for new students, rendered with Bootstrap 5 styling."""

    date_of_birth = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        label="Date of Birth"
    )

    class Meta:
        model = Student
        fields = [
            'student_name', 'parent_name', 'roll_number', 'mobile_number',
            'email', 'student_class', 'mode', 'address', 'date_of_birth', 'gender',
        ]
        widgets = {
            'student_name': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': "Enter student's full name"
            }),
            'parent_name': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': "Enter parent's full name"
            }),
            'roll_number': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': "Enter unique roll number"
            }),
            'mobile_number': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': "10-digit mobile number",
                'maxlength': '10'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control', 'placeholder': "student@example.com"
            }),
            'student_class': forms.Select(attrs={'class': 'form-select'}),
            'mode': forms.Select(attrs={'class': 'form-select'}),
            'address': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 3, 'placeholder': "Enter full address"
            }),
            'gender': forms.Select(attrs={'class': 'form-select'}),
        }

    def clean_roll_number(self):
        roll_number = self.cleaned_data.get('roll_number', '').strip()
        if Student.objects.filter(roll_number__iexact=roll_number).exists():
            raise forms.ValidationError("This roll number is already registered.")
        return roll_number

    def clean_mobile_number(self):
        mobile = self.cleaned_data.get('mobile_number', '').strip()
        if not mobile.isdigit() or len(mobile) != 10:
            raise forms.ValidationError("Enter a valid 10-digit mobile number.")
        return mobile


CLASS_INTERESTED_CHOICES = [
    ('', '-- Select Class / Course --'),
    ('Class 1', 'Class 1'),
    ('Class 2', 'Class 2'),
    ('Class 3', 'Class 3'),
    ('Class 4', 'Class 4'),
    ('Class 5', 'Class 5'),
    ('Class 6', 'Class 6'),
    ('Class 7', 'Class 7'),
    ('Class 8', 'Class 8'),
    ('Online Batch', 'Online Batch'),
    ('Offline Batch', 'Offline Batch'),
    ('Other', 'Other / General Enquiry'),
]


class ContactEnquiryForm(forms.Form):
    """Enquiry form submitted on the Contact page. Sends an email to the admin."""

    student_name = forms.CharField(
        max_length=150,
        label="Student Name",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': "Enter student's full name",
            'id': 'enquiry_student_name',
        })
    )
    parent_name = forms.CharField(
        max_length=150,
        label="Parent / Guardian Name",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': "Enter parent or guardian's name",
            'id': 'enquiry_parent_name',
        })
    )
    email = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': "you@example.com",
            'id': 'enquiry_email',
        })
    )
    phone = forms.CharField(
        max_length=10,
        label="Phone Number",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': "10-digit mobile number",
            'maxlength': '10',
            'id': 'enquiry_phone',
        })
    )
    course_interested = forms.ChoiceField(
        choices=CLASS_INTERESTED_CHOICES,
        label="Course / Class Interested In",
        widget=forms.Select(attrs={
            'class': 'form-select',
            'id': 'enquiry_course',
        })
    )
    message = forms.CharField(
        label="Message / Enquiry",
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': "Write your message or enquiry here...",
            'id': 'enquiry_message',
        })
    )

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError("Enter a valid 10-digit mobile number.")
        return phone

    def clean_course_interested(self):
        course = self.cleaned_data.get('course_interested', '').strip()
        if not course:
            raise forms.ValidationError("Please select a class or course.")
        return course
