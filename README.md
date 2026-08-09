# Aarya Tuft Shine Classes — Coaching Centre Website

A complete Django-based website for a coaching centre (Class 1–8), with an
admission system, Django Admin management, and a student dashboard that
gates class content behind admission submission.

## Tech Stack
- Backend: Django 5 (Python), SQLite database
- Frontend: HTML5, CSS3, Bootstrap 5, vanilla JavaScript
- Icons: Bootstrap Icons

## Project Structure
```
anshika_tuft_shine/
├── manage.py
├── requirements.txt
├── anshika_tuft_shine/        # Project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── coaching/                  # Main app
│   ├── models.py              # Student, StudyMaterial
│   ├── forms.py                # StudentAdmissionForm
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── migrations/
│   ├── templates/coaching/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── admission_form.html
│   │   ├── admission_success.html
│   │   ├── dashboard.html
│   │   ├── class_content.html
│   │   └── contact.html
│   └── static/coaching/
│       ├── css/style.css
│       └── js/script.js
├── media/                     # Uploaded PDFs (created at runtime)
└── templates/                 # (reserved for project-level templates)
```

## Setup Instructions

1. **Create & activate a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Apply migrations** (creates the SQLite database `db.sqlite3`):
   ```bash
   python manage.py migrate
   ```
   > A migration file (`coaching/migrations/0001_initial.py`) is already
   > included. If you change the models, run `python manage.py makemigrations`
   > again before `migrate`.

4. **Create an admin (superuser) account**:
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

6. **Open the site**:
   - Website: http://127.0.0.1:8000/
   - Admission Form: http://127.0.0.1:8000/admission/
   - Django Admin: http://127.0.0.1:8000/admin/

## How It Works

- **Admission Form** (`/admission/`): Collects Student Name, Parent's Name,
  Roll Number, Mobile Number, Email, Class, Mode, Address, Date of Birth,
  and Gender. On successful submission, the record is saved to SQLite and
  the browser is redirected to the **Admission Success** page
  (`/admission/success/`), which displays "Admission Submitted Successfully."
  The new student's ID is also stored in the session.

- **Student Dashboard** (`/dashboard/`): Only accessible once a student has
  submitted the admission form (checked via session). The student can select
  their class from a dropdown, but can only open the class that matches
  their own registered class — any other class attempt redirects back with
  an error message.

- **Class Content** (`/dashboard/class/<class_num>/`): Displays Mathematics
  notes, chapters, downloadable PDFs, video links (or a "coming soon"
  placeholder), and practice questions — sourced from the `StudyMaterial`
  model, manageable in Django Admin. If no material has been added yet for
  a class, friendly placeholder cards are shown instead.

- **Django Admin** (`/admin/`): Manage `Student` records — view, edit,
  delete, search (by name/roll number/mobile/email), and filter by Class
  and Mode (Online/Offline). Also manage `StudyMaterial` (notes, PDFs,
  video links, practice questions) per class/chapter.

- **Contact Page** (`/contact/`): Displays centre name, placeholder address,
  phone, email, a demo contact form, and an embedded Google Map placeholder
  (swap the iframe `src` with your actual Google Maps embed URL).

## Adding Study Material (as Admin)

1. Log in to `/admin/`.
2. Open **Study Materials** → **Add Study Material**.
3. Choose the Class, chapter number/title, add notes, optionally upload a
   PDF, add a video URL, and list practice questions (one per line).
4. Save — the content instantly appears on that class's content page for
   enrolled students.

## Notes for Production

- Change `SECRET_KEY` in `settings.py` and set `DEBUG = False`.
- Configure `ALLOWED_HOSTS` for your domain.
- Serve static/media files via a proper web server (Nginx/WhiteNoise) —
  `python manage.py collectstatic` before deployment.
- Replace the placeholder address/phone/email/map with real details.
- Consider switching to PostgreSQL/MySQL for production scale.
