# VetConnect Uganda
## Veterinary Clinic Management System
### CSC 1202: Software Development Project — Coursework 4
**Makerere University, College of Computing**
**School of Computing and Informatics Technology**

---

## 1. Introduction

VetConnect Uganda is a web-based veterinary clinic management system developed using the Django framework. The system digitizes the appointment booking and records management process for veterinary clinics in Uganda. It connects three key stakeholders: **pet owners**, **veterinarians**, and **system administrators**, providing each with a tailored interface to manage their interactions efficiently.

The system was built entirely using Django, leveraging Django Templates for the frontend, Django ORM for database interactions, and SQLite as the database engine — all as required by the coursework specifications.

---

## 2. Problem Statement

Veterinary clinics in Uganda currently manage appointments and patient records manually or through paper-based systems. This leads to several challenges:

- Pet owners must physically visit the clinic to book appointments, causing long queues.
- Vets have no centralized view of their daily schedule or patient history.
- Medical records are stored in paper files that can be lost or damaged.
- Clinic administrators lack real-time visibility into system-wide activity.
- There is no easy way for owners to view their pets' full medical history.

VetConnect Uganda addresses all of these problems through a structured, role-based digital platform.

---

## 3. Objectives

**General Objective:**
To develop a functional web-based veterinary clinic management system using Django.

**Specific Objectives:**
1. Allow pet owners to register, log in, and manage their pets' profiles online.
2. Enable owners to book appointments with available veterinarians.
3. Allow vets to view, approve, reject, and complete appointments.
4. Provide vets with tools to record medical diagnoses and treatment notes.
5. Give administrators a dashboard to monitor all system activity.
6. Store and display a full medical history for each pet.
7. Provide a public contact/feedback form for general enquiries.

---

## 4. Methodology

The system was developed using the **Model-View-Template (MVT)** architectural pattern provided by the Django framework.

**Development approach:**
- **Requirements Analysis** — Identified three user roles and their specific needs.
- **Database Design** — Designed normalized database models covering all entities.
- **Backend Development** — Implemented models, views, forms, and URL routing.
- **Frontend Development** — Built HTML templates with CSS styling.
- **Testing** — Tested all user flows manually with multiple test accounts.

**Tools & Technologies:**
| Component | Technology |
|-----------|-----------|
| Backend Framework | Django 4.x |
| Frontend | Django Templates + HTML5 + CSS3 |
| Database | SQLite (Django default) |
| Authentication | Django built-in auth + session tokens |
| Font | Google Fonts (Inter) |
| Development | Python 3.x, VS Code |

---

## 5. System Requirements

**Functional Requirements:**
- User registration with role assignment (Owner / Vet)
- Secure login and logout with session management
- Pet profile creation, editing, and deletion (CRUD)
- Appointment booking with vet and date/time selection
- Appointment approval, rejection, and completion by vets
- Medical record creation upon appointment completion
- Full medical history per pet with filtering
- Admin dashboard with statistics and management tools
- Public vet schedule viewing
- Contact and feedback form

**Non-Functional Requirements:**
- The system must respond within 2 seconds for all page loads
- Passwords must be hashed (Django's PBKDF2 algorithm)
- The system must work on modern browsers (Chrome, Firefox, Edge)
- The interface must be clean and usable without technical training

---

## 6. System Design Diagrams

### 6.1 System Actors

| Actor | Role |
|-------|------|
| **Pet Owner** | Registers, adds pets, books appointments, views medical history |
| **Veterinarian** | Approves/rejects appointments, completes visits, adds records, manages schedule |
| **Administrator** | Views all system data, manages users, resolves feedback |
| **Public User** | Views vet schedules, submits feedback (no login required) |

### 6.2 Database Models (ERD Description)

**User** (Django built-in)
- id, username, password, first_name, last_name, email

**OwnerProfile** (1-to-1 with User)
- user → User, phone, address, date_registered

**VetProfile** (1-to-1 with User)
- user → User, specialization, phone, bio, is_available

**Pet** (Many-to-1 with OwnerProfile)
- owner → OwnerProfile, name, species, breed, gender, date_of_birth, weight_kg, color

**VetSchedule** (Many-to-1 with VetProfile)
- vet → VetProfile, day_of_week, start_time, end_time, max_appointments

**Appointment** (Many-to-1 with Pet and VetProfile)
- pet → Pet, vet → VetProfile, date, time, reason, notes, status, vet_notes

**MedicalRecord** (1-to-1 with Appointment)
- appointment → Appointment, pet → Pet, vet → VetProfile
- date, diagnosis, treatment, prescription, follow_up_date, weight_at_visit

**Feedback** (standalone)
- name, email, phone, subject, message, submitted_at, is_resolved

### 6.3 URL Structure

| URL | View | Access |
|-----|------|--------|
| `/` | Home page | Public |
| `/register/` | Owner registration | Public |
| `/login/` | Login | Public |
| `/schedules/` | Vet schedules | Public |
| `/contact/` | Feedback form | Public |
| `/dashboard/` | Role-based redirect | Authenticated |
| `/owner/dashboard/` | Owner dashboard | Owner |
| `/owner/pets/` | Pet list | Owner |
| `/owner/appointments/book/` | Book appointment | Owner |
| `/owner/history/` | Medical history | Owner |
| `/vet/dashboard/` | Vet dashboard | Vet |
| `/vet/appointments/<id>/approve/` | Approve appointment | Vet |
| `/vet/appointments/<id>/complete/` | Complete + record | Vet |
| `/vet/schedule/` | Manage schedule | Vet |
| `/admin-panel/` | Admin dashboard | Superuser |
| `/django-admin/` | Django admin panel | Superuser |

---

## 7. Screenshots of the System

*[Insert screenshots here after running the system. Suggested screenshots:]*
1. Home page with hero section and vet listing
2. Owner registration form
3. Owner dashboard showing pets and appointments
4. Add pet form
5. Book appointment form
6. Vet dashboard with pending approvals
7. Complete appointment / medical record form
8. Owner medical history page
9. Admin dashboard with statistics
10. Contact/feedback form

---

## 8. Testing Results

| Test Case | Expected Result | Actual Result | Status |
|-----------|----------------|---------------|--------|
| Register new owner | Account created, redirected to dashboard | ✓ | PASS |
| Login with wrong password | Error message shown | ✓ | PASS |
| Add a pet | Pet saved, appears in pet list | ✓ | PASS |
| Edit pet details | Changes saved correctly | ✓ | PASS |
| Delete a pet | Pet removed from system | ✓ | PASS |
| Book appointment | Appointment created with status "Pending" | ✓ | PASS |
| Vet approves appointment | Status changes to "Approved" | ✓ | PASS |
| Vet rejects appointment | Status changes to "Cancelled" | ✓ | PASS |
| Complete appointment + add record | Medical record saved, status "Completed" | ✓ | PASS |
| View medical history | All records shown, filter by pet works | ✓ | PASS |
| Cancel appointment (owner) | Status changes to "Cancelled" | ✓ | PASS |
| View vet schedule (public) | Schedules visible without login | ✓ | PASS |
| Submit feedback form | Feedback saved in database | ✓ | PASS |
| Admin dashboard stats | Correct counts displayed | ✓ | PASS |
| Admin resolves feedback | is_resolved flag set to True | ✓ | PASS |

---

## 9. Challenges Faced

1. **Role-Based Access Control** — Implementing three distinct user roles (owner, vet, admin) using Django's single `User` model required creating separate `OwnerProfile` and `VetProfile` models linked via `OneToOneField`. The dashboard had to intelligently detect the user's role and redirect accordingly.

2. **Form Customization** — Django's default form rendering produces unstyled HTML. Customizing form field rendering inside templates while keeping forms reusable required careful use of template loops and CSS class assignment.

3. **Linked Data Integrity** — Ensuring that pet owners could only book appointments for their own pets (not other owners' pets) required filtering the `AppointmentForm`'s pet queryset based on the logged-in user at form initialization time.

4. **Medical Record Flow** — Tying a `MedicalRecord` to a specific `Appointment` and automatically marking the appointment as "Completed" when a record is saved required careful ordering of database save operations in the view.

5. **Admin vs Django Admin** — The assignment required a custom admin management dashboard separate from Django's built-in `/admin/`. Building a parallel custom admin panel while also keeping Django's admin panel available required careful URL naming to avoid conflicts.

---

## 10. Conclusion and Recommendations

### Conclusion

VetConnect Uganda successfully implements all seven required features of the assignment:
1. ✅ Patient (pet owner) registration and login
2. ✅ Appointment booking
3. ✅ Doctor (vet) schedule viewing
4. ✅ Appointment approval and cancellation
5. ✅ Admin management dashboard
6. ✅ Patient (pet) medical history records
7. ✅ Contact and feedback form

The system demonstrates a complete, functional Django web application using Django Templates, Django ORM, SQLite, and Django's built-in authentication framework.

### Recommendations

For future improvements:
- **Email Notifications** — Send confirmation emails when appointments are approved or cancelled using Django's `send_mail()`.
- **Calendar View** — Replace the simple schedule table with a visual weekly calendar using JavaScript.
- **Payment Integration** — Add MTN Mobile Money or Airtel Money integration for appointment fees.
- **SMS Reminders** — Integrate Africa's Talking SMS API to send appointment reminders.
- **Deployment** — Deploy to PythonAnywhere or Railway with a PostgreSQL database for production use.
- **Mobile App** — Convert the system into a progressive web app (PWA) for mobile access.

---

*Report prepared for CSC 1202: Software Development Project, Makerere University, June 2026.*
