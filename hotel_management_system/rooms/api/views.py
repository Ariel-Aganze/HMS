"""
Placeholder API views for rooms app
"""
from rest_framework.views import APIView
from rest_framework.response import Response

class RoomsListAPIView(APIView):
    def get(self, request):
        return Response({'message': 'API coming soon'})

class RoomsDetailAPIView(APIView):
    def get(self, request, pk):
        return Response({'message': 'API coming soon'})
    
class RoomTypeListAPIView(APIView):
    def get(self, request):
        return Response({'message': 'Room types API coming soon'})

