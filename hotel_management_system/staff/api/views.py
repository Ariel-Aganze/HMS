"""
Placeholder API views for staff app
"""
from rest_framework.views import APIView
from rest_framework.response import Response

class ScheduleAPIView(APIView):
    def get(self, request):
        return Response({'message': 'Schedule API coming soon'})

class StaffListAPIView(APIView):
    def get(self, request):
        return Response({'message': 'API coming soon'})

class StaffDetailAPIView(APIView):
    def get(self, request, pk):
        return Response({'message': 'API coming soon'})
