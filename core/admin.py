from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import OwnerProfile, VetProfile, Pet, VetSchedule, Appointment, MedicalRecord, Feedback


class OwnerInline(admin.StackedInline):
    model = OwnerProfile
    can_delete = False

class VetInline(admin.StackedInline):
    model = VetProfile
    can_delete = False

class UserAdmin(BaseUserAdmin):
    inlines = [OwnerInline, VetInline]

admin.site.unregister(User)
admin.site.register(User, UserAdmin)

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ['name', 'species', 'breed', 'owner', 'date_added']
    list_filter = ['species']
    search_fields = ['name', 'owner__user__username']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['pet', 'vet', 'date', 'time', 'reason', 'status']
    list_filter = ['status', 'date', 'reason']
    search_fields = ['pet__name', 'vet__user__username']

@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ['pet', 'vet', 'date', 'diagnosis']
    list_filter = ['date']
    search_fields = ['pet__name', 'diagnosis']

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'submitted_at', 'is_resolved']
    list_filter = ['subject', 'is_resolved']

@admin.register(VetProfile)
class VetProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'specialization', 'is_available']

@admin.register(VetSchedule)
class VetScheduleAdmin(admin.ModelAdmin):
    list_display = ['vet', 'day_of_week', 'start_time', 'end_time']
