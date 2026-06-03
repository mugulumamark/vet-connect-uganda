from django.db import models
from django.contrib.auth.models import User


class VetProfile(models.Model):
    """Doctor/Vet profile — linked to a Django User with is_staff=True."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='vet_profile')
    specialization = models.CharField(max_length=100, default='General Veterinary')
    phone = models.CharField(max_length=20, blank=True)
    bio = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr. {self.user.get_full_name() or self.user.username}"


class OwnerProfile(models.Model):
    """Pet owner profile — linked to a regular Django User."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='owner_profile')
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=200, blank=True)
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username}"


class Pet(models.Model):
    SPECIES_CHOICES = [
        ('dog', 'Dog'), ('cat', 'Cat'), ('bird', 'Bird'),
        ('rabbit', 'Rabbit'), ('cow', 'Cow'), ('goat', 'Goat'),
        ('pig', 'Pig'), ('other', 'Other'),
    ]
    GENDER_CHOICES = [('male', 'Male'), ('female', 'Female')]

    owner = models.ForeignKey(OwnerProfile, on_delete=models.CASCADE, related_name='pets')
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=20, choices=SPECIES_CHOICES)
    breed = models.CharField(max_length=100, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    date_of_birth = models.DateField(null=True, blank=True)
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    color = models.CharField(max_length=50, blank=True)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.species}) — {self.owner}"

    def age_display(self):
        if not self.date_of_birth:
            return "Unknown"
        from datetime import date
        today = date.today()
        years = today.year - self.date_of_birth.year
        months = today.month - self.date_of_birth.month
        if months < 0:
            years -= 1
            months += 12
        if years > 0:
            return f"{years} yr{'s' if years > 1 else ''}"
        return f"{months} month{'s' if months != 1 else ''}"


class VetSchedule(models.Model):
    DAYS = [
        ('Mon', 'Monday'), ('Tue', 'Tuesday'), ('Wed', 'Wednesday'),
        ('Thu', 'Thursday'), ('Fri', 'Friday'), ('Sat', 'Saturday'), ('Sun', 'Sunday'),
    ]
    vet = models.ForeignKey(VetProfile, on_delete=models.CASCADE, related_name='schedules')
    day_of_week = models.CharField(max_length=3, choices=DAYS)
    start_time = models.TimeField()
    end_time = models.TimeField()
    max_appointments = models.PositiveIntegerField(default=10)

    class Meta:
        ordering = ['day_of_week', 'start_time']

    def __str__(self):
        return f"{self.vet} — {self.get_day_of_week_display()} {self.start_time:%H:%M}–{self.end_time:%H:%M}"


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    REASON_CHOICES = [
        ('checkup', 'Routine Checkup'),
        ('vaccination', 'Vaccination'),
        ('surgery', 'Surgery'),
        ('emergency', 'Emergency'),
        ('grooming', 'Grooming'),
        ('dental', 'Dental Care'),
        ('other', 'Other'),
    ]

    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='appointments')
    vet = models.ForeignKey(VetProfile, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateField()
    time = models.TimeField()
    reason = models.CharField(max_length=20, choices=REASON_CHOICES, default='checkup')
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    vet_notes = models.TextField(blank=True, help_text="Notes added by vet after appointment")

    class Meta:
        ordering = ['-date', '-time']

    def __str__(self):
        return f"{self.pet.name} with {self.vet} on {self.date}"


class MedicalRecord(models.Model):
    """Created by vet after each completed appointment."""
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE, related_name='medical_record')
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='medical_records')
    vet = models.ForeignKey(VetProfile, on_delete=models.CASCADE, related_name='medical_records')
    date = models.DateField()
    diagnosis = models.TextField()
    treatment = models.TextField()
    prescription = models.TextField(blank=True)
    follow_up_date = models.DateField(null=True, blank=True)
    weight_at_visit = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"Record: {self.pet.name} on {self.date}"


class Feedback(models.Model):
    SUBJECT_CHOICES = [
        ('general', 'General Enquiry'),
        ('complaint', 'Complaint'),
        ('compliment', 'Compliment'),
        ('suggestion', 'Suggestion'),
    ]
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=20, choices=SUBJECT_CHOICES, default='general')
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.name} — {self.subject} ({self.submitted_at:%Y-%m-%d})"
