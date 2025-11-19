from django.urls import path
from .views import VehicleUserView

urlpatterns = [
    path('', VehicleUserView.as_view(), name='vehicle_user_list_create'),
    path('<int:pk>/', VehicleUserView.as_view(), name='vehicle_user_detail'),
]