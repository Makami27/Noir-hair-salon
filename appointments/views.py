from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.utils import timezone
from django.contrib import messages
from datetime import date, timedelta, datetime
from .models import Service, Stylist, Appointment
import json


def home(request):
    services = Service.objects.all()
    stylists = Stylist.objects.all()
    today = date.today()
    upcoming = Appointment.objects.filter(date__gte=today, status__in=['pending', 'confirmed']).count()
    total_today = Appointment.objects.filter(date=today).count()
    context = {
        'services': services,
        'stylists': stylists,
        'upcoming_count': upcoming,
        'today_count': total_today,
    }
    return render(request, 'appointments/home.html', context)


def book(request):
    if request.method == 'POST':
        service_id = request.POST.get('service')
        stylist_id = request.POST.get('stylist')
        appt_date = request.POST.get('date')
        appt_time = request.POST.get('time')
        client_name = request.POST.get('client_name')
        client_email = request.POST.get('client_email')
        client_phone = request.POST.get('client_phone', '')
        notes = request.POST.get('notes', '')

        service = get_object_or_404(Service, pk=service_id)
        stylist = get_object_or_404(Stylist, pk=stylist_id)

        apt = Appointment.objects.create(
            client_name=client_name,
            client_email=client_email,
            client_phone=client_phone,
            service=service,
            stylist=stylist,
            date=appt_date,
            time=appt_time,
            notes=notes,
        )
        messages.success(request, f'Appointment booked! Confirmation #{apt.pk}')
        return redirect('confirmation', pk=apt.pk)

    services = Service.objects.all()
    stylists = Stylist.objects.all()
    min_date = date.today().isoformat()
    max_date = (date.today() + timedelta(days=60)).isoformat()
    return render(request, 'appointments/book.html', {
        'services': services, 'stylists': stylists,
        'min_date': min_date, 'max_date': max_date,
    })


def confirmation(request, pk):
    appt = get_object_or_404(Appointment, pk=pk)
    return render(request, 'appointments/confirmation.html', {'appointment': appt})


def dashboard(request):
    today = date.today()
    filter_date = request.GET.get('date', today.isoformat())
    filter_stylist = request.GET.get('stylist', '')
    filter_status = request.GET.get('status', '')

    appointments = Appointment.objects.select_related('service', 'stylist').filter(date=filter_date)
    if filter_stylist:
        appointments = appointments.filter(stylist_id=filter_stylist)
    if filter_status:
        appointments = appointments.filter(status=filter_status)

    stylists = Stylist.objects.all()
    week_dates = [today + timedelta(days=i) for i in range(7)]

    # Stats
    stats = {
        'today': Appointment.objects.filter(date=today).count(),
        'pending': Appointment.objects.filter(status='pending', date__gte=today).count(),
        'confirmed': Appointment.objects.filter(status='confirmed', date__gte=today).count(),
        'this_week': Appointment.objects.filter(date__range=[today, today + timedelta(days=7)]).count(),
    }

    return render(request, 'appointments/dashboard.html', {
        'appointments': appointments,
        'stylists': stylists,
        'filter_date': filter_date,
        'filter_stylist': filter_stylist,
        'filter_status': filter_status,
        'week_dates': week_dates,
        'today': today,
        'stats': stats,
    })


def update_status(request, pk):
    if request.method == 'POST':
        appt = get_object_or_404(Appointment, pk=pk)
        new_status = request.POST.get('status')
        if new_status in ['pending', 'confirmed', 'cancelled', 'completed']:
            appt.status = new_status
            appt.save()
        return redirect(request.META.get('HTTP_REFERER', 'dashboard'))


def available_times(request):
    stylist_id = request.GET.get('stylist')
    date_str = request.GET.get('date')
    if not stylist_id or not date_str:
        return JsonResponse({'times': []})

    booked = Appointment.objects.filter(
        stylist_id=stylist_id, date=date_str, status__in=['pending', 'confirmed']
    ).values_list('time', flat=True)

    booked_strs = [t.strftime('%H:%M') for t in booked]
    all_times = []
    for h in range(9, 19):
        for m in [0, 30]:
            t = f"{h:02d}:{m:02d}"
            all_times.append({'time': t, 'available': t not in booked_strs})

    return JsonResponse({'times': all_times})
