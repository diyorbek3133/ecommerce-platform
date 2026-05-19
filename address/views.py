from django.shortcuts import render,get_object_or_404
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view,permission_classes
from .permissions import CityPermission,PickUpPointPermission
from .models import City,PickupPoint
from .serializers import CitySerializer,PickuPointSerializer

@api_view(["GET","POST","DELETE","PATCH"])
@permission_classes([CityPermission])
def city(request,pk=None):
    method = request.method
    if method == "GET":
        if not pk:
            
            data = City.objects.select_related("user")
            serializer = CitySerializer(data,many=True)
            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
            data=get_object_or_404(City,pk=pk)
            serializer = CitySerializer(data)
            return Response(serializer.data,status=status.HTTP_200_OK)
    elif method == "POST":
        serializer = CitySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif method == "DELETE":
        data = get_object_or_404(City,pk=pk)
        data.delete()
        return Response({"msg": "DELETED"},status=status.HTTP_204_NO_CONTENT)
    elif method == "PATCH":
        data = get_object_or_404(City,pk=pk)
        serializer=CitySerializer(data,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET","POST","DELETE","PATCH"])
@permission_classes([PickUpPointPermission])
def pickup_point(request,pk=None):
    method = request.method
    if method == "GET":
        if pk:
            
            data = get_object_or_404(PickupPoint,pk=pk)
            serializer = PickuPointSerializer(data,many=False)
            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
            data = PickupPoint.objects.select_related("city")
            serializer = PickuPointSerializer(data,many=True)
            return Response(serializer.data,status=status.HTTP_200_OK)

    elif method == "POST":
        serializer = PickuPointSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif method == "DELETE":
        data = get_object_or_404(PickupPoint,pk=pk)
        data.delete()
        return Response({"msg": "DELETED"},status=status.HTTP_204_NO_CONTENT)
    elif method == "PATCH":
        data=get_object_or_404(PickupPoint,pk=pk)
        serializer = PickuPointSerializer(data,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
