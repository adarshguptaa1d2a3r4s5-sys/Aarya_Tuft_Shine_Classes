from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import render, redirect, get_object_or_404

from .forms import StudentAdmissionForm, ContactEnquiryForm
from .models import Student, StudyMaterial, CLASS_CHOICES


def home(request):
    """Landing page: hero, about, why choose us, facilities, online/offline, contact."""
    return render(request, 'coaching/home.html')


def admission_form(request):
    """
    Admission form view. Students must submit this before they can access
    the class dashboard / class content pages.
    """
    if request.method == 'POST':
        form = StudentAdmissionForm(request.POST)
        if form.is_valid():
            student = form.save()
            # Store the admitted student's id in the session so that the
            # dashboard / class content pages can identify & restrict access.
            request.session['student_id'] = student.id
            request.session['student_class'] = student.student_class
            request.session['student_name'] = student.student_name
            return redirect('coaching:admission_success')
    else:
        form = StudentAdmissionForm()

    return render(request, 'coaching/admission_form.html', {'form': form})


def admission_success(request):
    """Confirmation page shown right after a successful admission submission."""
    student_id = request.session.get('student_id')
    student = None
    if student_id:
        student = Student.objects.filter(id=student_id).first()
    return render(request, 'coaching/admission_success.html', {'student': student})


def dashboard(request):
    """
    Student dashboard. Only accessible after admission form submission
    (i.e. a valid student_id exists in the session). The student can
    only view content for the class they registered for.
    """
    student_id = request.session.get('student_id')
    if not student_id:
        messages.warning(request, "Please complete the admission form first to access your dashboard.")
        return redirect('coaching:admission_form')

    student = get_object_or_404(Student, id=student_id)
    return render(request, 'coaching/dashboard.html', {
        'student': student,
        'class_choices': CLASS_CHOICES,
    })


def class_content(request, class_num):
    """
    Displays Mathematics notes, chapters, PDFs, videos and practice
    questions for a specific class. A student may only open the class
    that matches their own registered class.
    """
    student_id = request.session.get('student_id')
    if not student_id:
        messages.warning(request, "Please complete the admission form first to access class content.")
        return redirect('coaching:admission_form')

    student = get_object_or_404(Student, id=student_id)
    class_num = str(class_num)

    if class_num != student.student_class:
        messages.error(
            request,
            f"You are enrolled in Class {student.student_class}. "
            f"You do not have access to Class {class_num} content."
        )
        return redirect('coaching:dashboard')

    materials = StudyMaterial.objects.filter(student_class=class_num)

    return render(request, 'coaching/class_content.html', {
        'student': student,
        'selected_class': class_num,
        'materials': materials,
    })


def contact(request):
    """Contact page with enquiry form that emails the admin and student on submission."""
    if request.method == 'POST':
        form = ContactEnquiryForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            recipient = getattr(settings, 'ENQUIRY_RECIPIENT_EMAIL', '') or settings.EMAIL_HOST_USER

            # --- Email 1: Notify Admin ---
            admin_subject = 'New Student Enquiry - Coaching Website'
            admin_body = f"""You have received a new student enquiry from the Aarya Tuft Shine Classes website.

-------------------------------------------
  STUDENT DETAILS
-------------------------------------------
Student Name     : {data['student_name']}
Parent / Guardian: {data['parent_name']}
Email Address    : {data['email']}
Phone Number     : +91 {data['phone']}
Course / Class   : {data['course_interested']}

-------------------------------------------
  MESSAGE
-------------------------------------------
{data['message']}

-------------------------------------------
This email was automatically generated from the website contact form.
"""

            # --- Email 2: Confirmation to Student ---
            student_subject = 'Thank You for Your Enquiry - Aarya Tuft Shine Classes'
            student_body = f"""Dear {data['student_name']},

Thank you for reaching out to Aarya Tuft Shine Classes! We have received your enquiry and our team will get back to you shortly.

-------------------------------------------
  YOUR ENQUIRY DETAILS
-------------------------------------------
Student Name     : {data['student_name']}
Parent / Guardian: {data['parent_name']}
Phone Number     : +91 {data['phone']}
Course / Class   : {data['course_interested']}

Your Message:
{data['message']}

-------------------------------------------
  CONTACT US
-------------------------------------------
📍 Greater Noida Sector 16 B, Ajnara Homes L 1305
📞 +91 82994 60049
📧 anshikapnd971@gmail.com

We look forward to helping you on your learning journey!

Warm regards,
Aarya Tuft Shine Classes Team
"""

            try:
                # Send admin notification
                send_mail(
                    subject=admin_subject,
                    message=admin_body,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[recipient],
                    fail_silently=False,
                )
                # Send student confirmation
                send_mail(
                    subject=student_subject,
                    message=student_body,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[data['email']],
                    fail_silently=False,
                )
                messages.success(
                    request,
                    f"Thank you, {data['student_name']}! Your enquiry has been sent. "
                    f"A confirmation email has been sent to {data['email']}. We will contact you shortly."
                )
                return redirect('coaching:contact')
            except Exception:
                messages.error(
                    request,
                    "Sorry, we could not send your enquiry right now. Please try again or contact us directly by phone."
                )
    else:
        form = ContactEnquiryForm()


    return render(request, 'coaching/contact.html', {'form': form})
