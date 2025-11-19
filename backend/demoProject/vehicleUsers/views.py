from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import VehicleUser
from .serializers import VehicleUserSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from django.db.models import Q
from django.db.models.functions import Lower

# Create your views here.
class VehicleUserView(APIView):
    permission_classes=[IsAuthenticated]
    def post(self, request):
        serializer=VehicleUserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    def get(self, request,pk=None):
        search_query=request.query_params.get('search')
        ordering_param=request.query_params.get('ordering')
        if pk:
            try:
                user=VehicleUser.objects.get(pk=pk)
            except VehicleUser.DoesNotExist:
                return Response({'detail':'Vehicle user not found.'},status=status.HTTP_404_NOT_FOUND)
            serializer=VehicleUserSerializer(user)
            return Response(serializer.data,status=status.HTTP_200_OK)
        users=VehicleUser.objects.all()
        if search_query:
            users=users.filter(
                Q(name__icontains=search_query)|
                Q(email__icontains=search_query)|
                Q(mobile_number__icontains=search_query)|
                Q(vehicle_number__icontains=search_query)
            )
        if ordering_param:
            if ordering_param=='name':
                users=users.order_by(Lower('name'))
            elif ordering_param=='-name':
                users=users.order_by(Lower('name').desc())
            else:
                users=users.order_by(ordering_param)
        # else:
        #     users=VehicleUser.objects.all()


        # users=VehicleUser.objects.all()
        paginator=PageNumberPagination()
        paginated_users=paginator.paginate_queryset(users,request)
        serializer=VehicleUserSerializer(paginated_users,many=True)
        # return Response(serializer.data,status=status.HTTP_200_OK)
        return paginator.get_paginated_response(serializer.data)
    def patch(self, request, pk):
        try:
            user=VehicleUser.objects.get(pk=pk)
        except VehicleUser.DoesNotExist:
            return Response({'detail':'Vehicle user not found.'},status=status.HTTP_404_NOT_FOUND)
        serializer=VehicleUserSerializer(user,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request, pk):
        try:
            user=VehicleUser.objects.get(pk=pk)
        except VehicleUser.DoesNotExist:
            return Response({'detail':'Vehicle user not found.'},status=status.HTTP_404_NOT_FOUND)
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)