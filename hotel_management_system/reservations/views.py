from django.shortcuts import render
from django.views.generic import View
from django.contrib.auth.mixins import LoginRequiredMixin

class ReservationListView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Reservations'})

class ReservationCreateView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'New Reservation'})

class CalendarView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Reservation Calendar'})

class ReservationDetailView(LoginRequiredMixin, View):
    def get(self, request, pk):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Reservation Details'})

class ReservationUpdateView(LoginRequiredMixin, View):
    def get(self, request, pk):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Edit Reservation'})

class CheckInView(LoginRequiredMixin, View):
    def get(self, request, pk):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Check In'})

class CheckOutView(LoginRequiredMixin, View):
    def get(self, request, pk):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Check Out'})
