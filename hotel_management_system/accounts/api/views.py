from rest_framework.views import APIView
from rest_framework.response import Response

class UserListAPIView(APIView):
    def get(self, request):
        return Response({'message': 'API coming soon'})

class UserDetailAPIView(APIView):
    def get(self, request, pk):
        return Response({'message': 'API coming soon'})

class RoleListAPIView(APIView):
    def get(self, request):
        return Response({'message': 'API coming soon'})
