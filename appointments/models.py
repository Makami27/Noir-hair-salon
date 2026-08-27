from django.db import models
from django.utils import timezone


class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    duration_minutes = models.IntegerField(default=60)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    icon = models.CharField(max_length=50, default='✂️')
    image = models.ImageField(
        upload_to='services/', blank=True, null=True,
        help_text='Primary showcase photo for this service.'
    )
    image_alt = models.ImageField(
        upload_to='services/', blank=True, null=True,
        help_text="Optional second photo (e.g. a men's version) shown via a toggle on the card."
    )
    image_alt_label = models.CharField(
        max_length=30, blank=True, default='For Men',
        help_text='Label shown on the toggle button for the alternate photo.'
    )

    def __str__(self):
        return self.name


class Stylist(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    specialties = models.CharField(max_length=200, blank=True)
    avatar_initials = models.CharField(max_length=3, default='?')

    def __str__(self):
        return self.name


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]

    client_name = models.CharField(max_length=100)
    client_email = models.EmailField()
    client_phone = models.CharField(max_length=20, blank=True)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    stylist = models.ForeignKey(Stylist, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date', 'time']

    def __str__(self):
        return f"{self.client_name} - {self.service.name} on {self.date}"
