from . import models
from rest_framework import serializers
from rest_framework.views import APIView

class VehicleUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.VehicleUser
        fields = ['id', 'name', 'email', 'mobile_number', 'vehicle_number', 'created_at']