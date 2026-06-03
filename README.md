# VetConnect Uganda — Setup & Run Guide

## Quick Start (3 steps)

### Step 1 — Create virtual environment
```bash
cd vetconnect
python -m venv venv

# Activate (Mac/Linux):
source venv/bin/activate

# Activate (Windows):
venv\Scripts\activate
```

### Step 2 — Install dependencies
```bash
pip install django Pillow
```

### Step 3 — Run the server
```bash
python manage.py runserver
```

Open: **http://127.0.0.1:8000**

---

## Pre-created Test Accounts

| Role | Username | Password | Notes |
|------|----------|----------|-------|
| Admin | admin | admin123 | Full admin panel access |
| Vet | dr_nakato | vet123 | Small Animals specialist |
| Vet | dr_okello | vet123 | Livestock specialist |

Register a new **Pet Owner** account at /register/

---

## Key URLs

| URL | What you see |
|-----|-------------|
| http://localhost:8000/ | Home page |
| http://localhost:8000/register/ | Owner registration |
| http://localhost:8000/login/ | Login |
| http://localhost:8000/schedules/ | Public vet schedules |
| http://localhost:8000/contact/ | Feedback form |
| http://localhost:8000/dashboard/ | Auto-redirects by role |
| http://localhost:8000/admin-panel/ | Custom admin (login as admin) |
| http://localhost:8000/django-admin/ | Django admin (login as admin) |

---

## Folder Structure
```
vetconnect/
├── core/               # Main Django app
│   ├── models.py       # All database models
│   ├── views.py        # All page logic
│   ├── forms.py        # All Django forms
│   ├── urls.py         # URL routing
│   └── admin.py        # Django admin config
├── vetconnect/         # Project config
│   ├── settings.py
│   └── urls.py
├── templates/          # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── auth/
│   ├── owner/
│   ├── vet/
│   ├── admin_panel/
│   └── public/
├── static/css/
│   └── style.css
├── db.sqlite3          # Auto-created database
├── REPORT_TEMPLATE.md  # Your assignment report (fill in screenshots)
└── manage.py
```

## Deployment (PythonAnywhere — free)
1. Create account at pythonanywhere.com
2. Upload your zipped project
3. Set up a Web App with Django
4. Run migrations on their console
5. Submit the URL in your assignment
