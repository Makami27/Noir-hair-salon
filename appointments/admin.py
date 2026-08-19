from django.contrib import admin
from .models import Service, Stylist, Appointment

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'duration_minutes', 'price', 'icon']

@admin.register(Stylist)
class StylistAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialties']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['client_name', 'service', 'stylist', 'date', 'time', 'status']
    list_filter = ['status', 'date', 'stylist']
    search_fields = ['client_name', 'client_email']
