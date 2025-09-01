import os

apps = ["rooms", "reservations", "customers", "staff", "payments"]

for app in apps:
    path = os.path.join(app, "api")
    os.makedirs(path, exist_ok=True)  # create api folder if it doesn't exist
    file_path = os.path.join(path, "views.py")
    
    class_name = app.capitalize()
    content = f'''"""
Placeholder API views for {app} app
"""
from rest_framework.views import APIView
from rest_framework.response import Response

class {class_name}ListAPIView(APIView):
    def get(self, request):
        return Response({{'message': 'API coming soon'}})

class {class_name}DetailAPIView(APIView):
    def get(self, request, pk):
        return Response({{'message': 'API coming soon'}})
'''
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"{file_path} created.")
