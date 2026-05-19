from django.shortcuts import render
from .serializers import RegisterSerializer,LoginSerializer,GetSerializer
from .models import User
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from faker import Faker
from django.shortcuts import get_object_or_404
from .permissions import UserPermission
from rest_framework.permissions import IsAuthenticated
faker =Faker()
@api_view(["POST"])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(["POST"])
def login(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        user=serializer.validated_data["user"]
        refreshToken = RefreshToken.for_user(user=user)
        return Response({
            "username": str(user.username),
            "refresh": str(refreshToken),
            "access": str(refreshToken.access_token),
            "is_admin": user.role
        },status=status.HTTP_200_OK)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET","PATCH","DELETE"])
@permission_classes([UserPermission])
def manage_user(request,uuid=None):
    if request.method == "GET":
        user = User.objects.all()
        serilizer = GetSerializer(user,many=True)
        return Response(serilizer.data,status=status.HTTP_200_OK)
    elif request.method=="PATCH":
        user = get_object_or_404(User,id=uuid)
        serilizer = GetSerializer(user,data=request.data,partial=True)
        if serilizer.is_valid():
            serilizer.save()
            return Response(serilizer.data,status=status.HTTP_200_OK)
        return Response(serilizer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
        user = get_object_or_404(User,pk=uuid)
        user.delete()
        return Response({"msg": "Deleted"},status=status.HTTP_200_OK)
    
    
