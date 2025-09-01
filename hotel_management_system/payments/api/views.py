"""
Placeholder API views for payments app
"""
from rest_framework.views import APIView
from rest_framework.response import Response

class PaymentsListAPIView(APIView):
    def get(self, request):
        return Response({'message': 'API coming soon'})

class PaymentsDetailAPIView(APIView):
    def get(self, request, pk):
        return Response({'message': 'API coming soon'})
    
class InitiatePaymentAPIView(APIView):
    def post(self, request):
        return Response({'message': 'Payment initiation API coming soon'})

class VerifyPaymentAPIView(APIView):
    def post(self, request):
        return Response({'message': 'Payment verification API coming soon'})

