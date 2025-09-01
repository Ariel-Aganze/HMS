"""
Placeholder API views for customers app
"""
from rest_framework.views import APIView
from rest_framework.response import Response

class CustomersListAPIView(APIView):
    def get(self, request):
        return Response({'message': 'API coming soon'})

class CustomersDetailAPIView(APIView):
    def get(self, request, pk):
        return Response({'message': 'API coming soon'})
