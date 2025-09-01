from django.urls import path
from . import views

app_name = 'rooms'

urlpatterns = [
    path('', views.RoomListView.as_view(), name='list'),
    path('floor-plan/', views.FloorPlanView.as_view(), name='floor_plan'),
    path('types/', views.RoomTypeListView.as_view(), name='types'),
    path('create/', views.RoomCreateView.as_view(), name='create'),
    path('<int:pk>/', views.RoomDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.RoomUpdateView.as_view(), name='edit'),
]