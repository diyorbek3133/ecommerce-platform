from django.shortcuts import render
from .serializers import PostSerializer,GetSerializer,CategorySerializer
from .models import Product,Category
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .permissions import ProductPermission,CategoryPermission



@api_view(["POST","GET","PATCH","DELETE"])
@permission_classes([ProductPermission])
def product_customer(request,pk=None):
    method = request.method
    if method == "POST":
        serializer = PostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(customer=request.user)
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif method == "GET":
        product = Product.objects.select_related("customer").filter(customer=request.user)
        serializer = GetSerializer(product,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif method == "PATCH":
        product = get_object_or_404(Product,id=pk)
        serializer = PostSerializer(product,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif method == "DELETE":
        product = get_object_or_404(Product,id=pk)
        product.delete()
        return Response({"msg": "product was Deleted"})
    return Response({"msg": "no method"})

    
@api_view(["POST","GET","PATCH","DELETE"])
@permission_classes([CategoryPermission])
def category(request,pk=None):
    method = request.method
    if method == "GET":
        category = Category.objects.select_related("user").all()
        serializer = CategorySerializer(category,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif method == "POST":

        data,created = Category.objects.get_or_create(
            user=request.user,
            name=request.data.get("name"),
            image=request.data["image"]
        )

        if not created:
            return Response({"msg": "this category already exists"},status=status.HTTP_400_BAD_REQUEST)
        serializer = CategorySerializer(data)
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    elif method =="PATCH":
        category = get_object_or_404(Category,pk=pk)
        serializer = CategorySerializer(category,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif method == "DELETE":
        category=get_object_or_404(Category,pk=pk)
        category.delete()
        return Response({"msg":"Deleted"},status=status.HTTP_204_NO_CONTENT)
    

