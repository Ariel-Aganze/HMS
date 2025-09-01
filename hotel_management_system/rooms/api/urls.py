from django.urls import path
from . import views

urlpatterns = [
    path('', views.RoomsListAPIView.as_view(), name='room-list'),
    path('<int:pk>/', views.RoomsDetailAPIView.as_view(), name='room-detail'),
    path('types/', views.RoomTypeListAPIView.as_view(), name='roomtype-list'),
]