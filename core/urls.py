from django.urls import path
from . import views

urlpatterns = [
    # Public
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('schedules/', views.vet_schedule_public, name='vet_schedule_public'),
    path('contact/', views.contact, name='contact'),

    # Dashboard router
    path('dashboard/', views.dashboard, name='dashboard'),

    # Owner
    path('owner/dashboard/', views.owner_dashboard, name='owner_dashboard'),
    path('owner/pets/', views.pet_list, name='pet_list'),
    path('owner/pets/add/', views.pet_add, name='pet_add'),
    path('owner/pets/<int:pk>/edit/', views.pet_edit, name='pet_edit'),
    path('owner/pets/<int:pk>/delete/', views.pet_delete, name='pet_delete'),
    path('owner/pets/<int:pk>/', views.pet_detail, name='pet_detail'),
    path('owner/appointments/', views.my_appointments, name='my_appointments'),
    path('owner/appointments/book/', views.book_appointment, name='book_appointment'),
    path('owner/appointments/<int:pk>/cancel/', views.cancel_appointment, name='cancel_appointment'),
    path('owner/history/', views.medical_history, name='medical_history'),

    # Vet
    path('vet/dashboard/', views.vet_dashboard, name='vet_dashboard'),
    path('vet/appointments/', views.vet_appointments, name='vet_appointments'),
    path('vet/appointments/<int:pk>/approve/', views.approve_appointment, name='approve_appointment'),
    path('vet/appointments/<int:pk>/reject/', views.reject_appointment, name='reject_appointment'),
    path('vet/appointments/<int:pk>/complete/', views.complete_appointment, name='complete_appointment'),
    path('vet/schedule/', views.vet_schedule_manage, name='vet_schedule_manage'),
    path('vet/schedule/<int:pk>/delete/', views.vet_schedule_delete, name='vet_schedule_delete'),

    # Admin Panel
    path('admin-panel/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-panel/users/', views.admin_users, name='admin_users'),
    path('admin-panel/appointments/', views.admin_appointments, name='admin_appointments'),
    path('admin-panel/feedback/', views.admin_feedback, name='admin_feedback'),
    path('admin-panel/records/', views.admin_medical_records, name='admin_medical_records'),
]
