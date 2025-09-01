"""
Placeholder API views for reservations app
"""
from rest_framework.views import APIView
from rest_framework.response import Response

class AvailabilityAPIView(APIView):
    def get(self, request):
        return Response({'message': 'Availability API coming soon'})

class ReservationsListAPIView(APIView):
    def get(self, request):
        return Response({'message': 'API coming soon'})

class ReservationsDetailAPIView(APIView):
    def get(self, request, pk):
        return Response({'message': 'API coming soon'})
