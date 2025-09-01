"""
Placeholder views for Rooms app
"""
from django.shortcuts import render
from django.views.generic import View, ListView
from django.contrib.auth.mixins import LoginRequiredMixin

class RoomListView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Room Management'})

class FloorPlanView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Floor Plan'})

class RoomTypeListView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Room Types'})

class RoomCreateView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Create Room'})

class RoomDetailView(LoginRequiredMixin, View):
    def get(self, request, pk):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Room Details'})

class RoomUpdateView(LoginRequiredMixin, View):
    def get(self, request, pk):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Edit Room'})
