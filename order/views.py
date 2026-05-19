from django.shortcuts import render,get_object_or_404
from .permissions import OrderPermission
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view,permission_classes
from .serializers import OrderSerializer,OrderGetSerializer,OrderPatchSerializer
from .models import Order,OrderItems
from address.models import City,PickupPoint
from cart.models import CartItems
@api_view(["GET","POST","DELETE","PATCH"])
@permission_classes([OrderPermission])
def order(request,pk=None):
    method = request.method
    user = request.user
    if method == "GET":
        data = Order.objects.select_related("user","city","pickupoint").filter(
            user = user
        )
        data = OrderGetSerializer(data,many=True).data

        return Response(data)
    elif method == "POST":
        serializer = OrderSerializer(data=request.data,context={"request": request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "PATCH":
        data=get_object_or_404(Order,pk=pk)
        serializer = OrderPatchSerializer(instance=data,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
