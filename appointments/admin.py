from django.contrib import admin
from django.utils.html import format_html
from .models import Service, Stylist, Appointment

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'duration_minutes', 'price', 'icon', 'thumbnail']
    fields = ['name', 'description', 'duration_minutes', 'price', 'icon',
              'image', 'image_alt', 'image_alt_label']

    def thumbnail(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:40px;width:40px;object-fit:cover;border-radius:4px;">', obj.image.url)
        return '—'
    thumbnail.short_description = 'Photo'

@admin.register(Stylist)
class StylistAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialties']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['client_name', 'service', 'stylist', 'date', 'time', 'status']
    list_filter = ['status', 'date', 'stylist']
    search_fields = ['client_name', 'client_email']
