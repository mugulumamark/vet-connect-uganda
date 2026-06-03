from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Count, Q
from datetime import date, timedelta

from .models import (
    OwnerProfile, VetProfile, Pet, VetSchedule,
    Appointment, MedicalRecord, Feedback
)
from .forms import (
    OwnerRegistrationForm, PetForm, AppointmentForm,
    MedicalRecordForm, FeedbackForm, VetScheduleForm
)

# ── Helpers ────────────────────────────────────────────────────────────────────

def is_vet(user):
    return hasattr(user, 'vet_profile')

def is_owner(user):
    return hasattr(user, 'owner_profile')


# ── Public pages ───────────────────────────────────────────────────────────────

def home(request):
    vets = VetProfile.objects.filter(is_available=True).select_related('user')[:6]
    total_pets = Pet.objects.count()
    total_appointments = Appointment.objects.count()
    total_vets = VetProfile.objects.count()
    return render(request, 'home.html', {
        'vets': vets,
        'total_pets': total_pets,
        'total_appointments': total_appointments,
        'total_vets': total_vets,
    })


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = OwnerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to VetConnect Uganda, {user.first_name}!')
            return redirect('dashboard')
    else:
        form = OwnerRegistrationForm()
    return render(request, 'auth/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('dashboard')
        messages.error(request, 'Invalid username or password.')
    return render(request, 'auth/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


def vet_schedule_public(request):
    """Public page — anyone can view vet schedules."""
    vets = VetProfile.objects.filter(is_available=True).prefetch_related('schedules')
    return render(request, 'public/vet_schedule.html', {'vets': vets})


def contact(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Your message has been received.')
            return redirect('contact')
    else:
        form = FeedbackForm()
    return render(request, 'public/contact.html', {'form': form})


# ── Dashboard router ───────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    if request.user.is_superuser or request.user.is_staff and not hasattr(request.user, 'vet_profile'):
        return redirect('admin_dashboard')
    if is_vet(request.user):
        return redirect('vet_dashboard')
    if is_owner(request.user):
        return redirect('owner_dashboard')
    return redirect('home')


# ── Owner views ────────────────────────────────────────────────────────────────

@login_required
def owner_dashboard(request):
    owner = get_object_or_404(OwnerProfile, user=request.user)
    pets = Pet.objects.filter(owner=owner)
    upcoming = Appointment.objects.filter(
        pet__owner=owner,
        status__in=['pending', 'approved'],
        date__gte=date.today()
    ).select_related('vet__user', 'pet').order_by('date', 'time')[:5]
    recent_records = MedicalRecord.objects.filter(
        pet__owner=owner
    ).select_related('pet', 'vet__user').order_by('-date')[:5]
    return render(request, 'owner/dashboard.html', {
        'owner': owner,
        'pets': pets,
        'upcoming': upcoming,
        'recent_records': recent_records,
    })


@login_required
def pet_list(request):
    owner = get_object_or_404(OwnerProfile, user=request.user)
    pets = Pet.objects.filter(owner=owner)
    return render(request, 'owner/pets.html', {'pets': pets})


@login_required
def pet_add(request):
    owner = get_object_or_404(OwnerProfile, user=request.user)
    if request.method == 'POST':
        form = PetForm(request.POST)
        if form.is_valid():
            pet = form.save(commit=False)
            pet.owner = owner
            pet.save()
            messages.success(request, f'{pet.name} has been added!')
            return redirect('pet_list')
    else:
        form = PetForm()
    return render(request, 'owner/pet_form.html', {'form': form, 'action': 'Add'})


@login_required
def pet_edit(request, pk):
    owner = get_object_or_404(OwnerProfile, user=request.user)
    pet = get_object_or_404(Pet, pk=pk, owner=owner)
    if request.method == 'POST':
        form = PetForm(request.POST, instance=pet)
        if form.is_valid():
            form.save()
            messages.success(request, f'{pet.name} updated.')
            return redirect('pet_list')
    else:
        form = PetForm(instance=pet)
    return render(request, 'owner/pet_form.html', {'form': form, 'action': 'Edit', 'pet': pet})


@login_required
def pet_delete(request, pk):
    owner = get_object_or_404(OwnerProfile, user=request.user)
    pet = get_object_or_404(Pet, pk=pk, owner=owner)
    if request.method == 'POST':
        pet.delete()
        messages.success(request, f'{pet.name} removed.')
        return redirect('pet_list')
    return render(request, 'owner/pet_confirm_delete.html', {'pet': pet})


@login_required
def pet_detail(request, pk):
    owner = get_object_or_404(OwnerProfile, user=request.user)
    pet = get_object_or_404(Pet, pk=pk, owner=owner)
    records = MedicalRecord.objects.filter(pet=pet).select_related('vet__user')
    appointments = Appointment.objects.filter(pet=pet).select_related('vet__user')
    return render(request, 'owner/pet_detail.html', {
        'pet': pet, 'records': records, 'appointments': appointments
    })


@login_required
def book_appointment(request):
    owner = get_object_or_404(OwnerProfile, user=request.user)
    if request.method == 'POST':
        form = AppointmentForm(owner=owner, data=request.POST)
        if form.is_valid():
            appt = form.save(commit=False)
            appt.status = 'pending'
            appt.save()
            messages.success(request, 'Appointment booked! Awaiting vet approval.')
            return redirect('my_appointments')
    else:
        form = AppointmentForm(owner=owner)
    vets = VetProfile.objects.filter(is_available=True).select_related('user')
    return render(request, 'owner/book_appointment.html', {'form': form, 'vets': vets})


@login_required
def my_appointments(request):
    owner = get_object_or_404(OwnerProfile, user=request.user)
    appointments = Appointment.objects.filter(
        pet__owner=owner
    ).select_related('vet__user', 'pet').order_by('-date', '-time')
    return render(request, 'owner/appointments.html', {'appointments': appointments})


@login_required
def cancel_appointment(request, pk):
    owner = get_object_or_404(OwnerProfile, user=request.user)
    appt = get_object_or_404(Appointment, pk=pk, pet__owner=owner)
    if appt.status in ['pending', 'approved']:
        appt.status = 'cancelled'
        appt.save()
        messages.success(request, 'Appointment cancelled.')
    return redirect('my_appointments')


@login_required
def medical_history(request):
    owner = get_object_or_404(OwnerProfile, user=request.user)
    records = MedicalRecord.objects.filter(
        pet__owner=owner
    ).select_related('pet', 'vet__user').order_by('-date')
    pets = Pet.objects.filter(owner=owner)
    pet_filter = request.GET.get('pet')
    if pet_filter:
        records = records.filter(pet__id=pet_filter)
    return render(request, 'owner/medical_history.html', {
        'records': records, 'pets': pets, 'pet_filter': pet_filter
    })


# ── Vet views ──────────────────────────────────────────────────────────────────

@login_required
def vet_dashboard(request):
    vet = get_object_or_404(VetProfile, user=request.user)
    today = date.today()
    today_appts = Appointment.objects.filter(
        vet=vet, date=today, status='approved'
    ).select_related('pet__owner__user')
    pending = Appointment.objects.filter(
        vet=vet, status='pending'
    ).select_related('pet__owner__user').order_by('date', 'time')
    upcoming = Appointment.objects.filter(
        vet=vet, status='approved', date__gte=today
    ).select_related('pet__owner__user').order_by('date', 'time')[:10]
    return render(request, 'vet/dashboard.html', {
        'vet': vet,
        'today_appts': today_appts,
        'pending': pending,
        'upcoming': upcoming,
        'today': today,
    })


@login_required
def vet_appointments(request):
    vet = get_object_or_404(VetProfile, user=request.user)
    appointments = Appointment.objects.filter(vet=vet).select_related('pet__owner__user').order_by('-date')
    return render(request, 'vet/appointments.html', {'appointments': appointments, 'vet': vet})


@login_required
def approve_appointment(request, pk):
    vet = get_object_or_404(VetProfile, user=request.user)
    appt = get_object_or_404(Appointment, pk=pk, vet=vet)
    appt.status = 'approved'
    appt.save()
    messages.success(request, f'Appointment for {appt.pet.name} approved.')
    return redirect('vet_dashboard')


@login_required
def reject_appointment(request, pk):
    vet = get_object_or_404(VetProfile, user=request.user)
    appt = get_object_or_404(Appointment, pk=pk, vet=vet)
    appt.status = 'cancelled'
    appt.save()
    messages.success(request, f'Appointment cancelled.')
    return redirect('vet_dashboard')


@login_required
def complete_appointment(request, pk):
    vet = get_object_or_404(VetProfile, user=request.user)
    appt = get_object_or_404(Appointment, pk=pk, vet=vet)
    if request.method == 'POST':
        form = MedicalRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.appointment = appt
            record.pet = appt.pet
            record.vet = vet
            record.date = appt.date
            record.save()
            appt.status = 'completed'
            appt.vet_notes = request.POST.get('vet_notes', '')
            appt.save()
            messages.success(request, 'Appointment completed and medical record saved.')
            return redirect('vet_dashboard')
    else:
        form = MedicalRecordForm()
    return render(request, 'vet/complete_appointment.html', {'form': form, 'appt': appt})


@login_required
def vet_schedule_manage(request):
    vet = get_object_or_404(VetProfile, user=request.user)
    schedules = VetSchedule.objects.filter(vet=vet)
    if request.method == 'POST':
        form = VetScheduleForm(request.POST)
        if form.is_valid():
            schedule = form.save(commit=False)
            schedule.vet = vet
            schedule.save()
            messages.success(request, 'Schedule slot added.')
            return redirect('vet_schedule_manage')
    else:
        form = VetScheduleForm()
    return render(request, 'vet/schedule.html', {'schedules': schedules, 'form': form})


@login_required
def vet_schedule_delete(request, pk):
    vet = get_object_or_404(VetProfile, user=request.user)
    schedule = get_object_or_404(VetSchedule, pk=pk, vet=vet)
    schedule.delete()
    messages.success(request, 'Schedule slot removed.')
    return redirect('vet_schedule_manage')


# ── Admin views ────────────────────────────────────────────────────────────────

def admin_required(view_func):
    return user_passes_test(lambda u: u.is_superuser)(view_func)


@login_required
@admin_required
def admin_dashboard(request):
    stats = {
        'total_owners': OwnerProfile.objects.count(),
        'total_vets': VetProfile.objects.count(),
        'total_pets': Pet.objects.count(),
        'total_appointments': Appointment.objects.count(),
        'pending': Appointment.objects.filter(status='pending').count(),
        'approved': Appointment.objects.filter(status='approved').count(),
        'completed': Appointment.objects.filter(status='completed').count(),
        'feedback': Feedback.objects.filter(is_resolved=False).count(),
    }
    recent_appointments = Appointment.objects.select_related(
        'pet__owner__user', 'vet__user'
    ).order_by('-created_at')[:10]
    recent_feedback = Feedback.objects.order_by('-submitted_at')[:5]
    return render(request, 'admin_panel/dashboard.html', {
        'stats': stats,
        'recent_appointments': recent_appointments,
        'recent_feedback': recent_feedback,
    })


@login_required
@admin_required
def admin_users(request):
    owners = OwnerProfile.objects.select_related('user').annotate(pet_count=Count('pets'))
    vets = VetProfile.objects.select_related('user')
    return render(request, 'admin_panel/users.html', {'owners': owners, 'vets': vets})


@login_required
@admin_required
def admin_appointments(request):
    appointments = Appointment.objects.select_related(
        'pet__owner__user', 'vet__user'
    ).order_by('-date')
    status_filter = request.GET.get('status', '')
    if status_filter:
        appointments = appointments.filter(status=status_filter)
    return render(request, 'admin_panel/appointments.html', {
        'appointments': appointments, 'status_filter': status_filter
    })


@login_required
@admin_required
def admin_feedback(request):
    feedbacks = Feedback.objects.order_by('-submitted_at')
    if request.method == 'POST':
        fid = request.POST.get('feedback_id')
        fb = get_object_or_404(Feedback, pk=fid)
        fb.is_resolved = True
        fb.save()
        messages.success(request, 'Marked as resolved.')
        return redirect('admin_feedback')
    return render(request, 'admin_panel/feedback.html', {'feedbacks': feedbacks})


@login_required
@admin_required
def admin_medical_records(request):
    records = MedicalRecord.objects.select_related(
        'pet__owner__user', 'vet__user'
    ).order_by('-date')
    return render(request, 'admin_panel/medical_records.html', {'records': records})
