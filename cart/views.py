from django.shortcuts import render,get_object_or_404
from product.models import Product,Category
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view,permission_classes
from .serializers import ProductGetSerializer,CategoryGetSerializer,CartItemSerializers,CartItemSerializerss
from .permissions import ProductPermission,CartItemPermission
from .models import CartItems,Cart


@api_view(["GET"])
@permission_classes([ProductPermission])
def product_customer(request):
    data = Product.objects.select_related("customer","category").all()
    serializer = ProductGetSerializer(data,many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["GET"])
@permission_classes([ProductPermission])
def product_category(request):
    category = Category.objects.select_related("user").prefetch_related("product_set").all()
    serializer = CategoryGetSerializer(category,many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)



@api_view(["GET","POST","PATCH","DELETE"])
@permission_classes([CartItemPermission])
def cart_items(request,pk=None):
    method = request.method
    if request.method == "GET":
        data = CartItems.objects.select_related("cart","product").filter(cart__owner=request.user).all()
        serializer = CartItemSerializers(data,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif method == "POST":
        cart=Cart.objects.get(owner=request.user)
        serializer = CartItemSerializerss(data=request.data)
        if serializer.is_valid():
            serializer.save(cart=cart)
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_201_CREATED)
    elif method == "PATCH":
        data = get_object_or_404(CartItems,pk=pk)
        serializer = CartItemSerializers(data,data=request.data,partial=True,context={"pk": pk})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    elif method == "DELETE":
        data = get_object_or_404(CartItems,pk=pk)
        data.delete()
        return Response({"msg":"DELETED"},status=status.HTTP_204_NO_CONTENT)


@api_view(["GET"])
def cart_s(request):
    cartitem_id = request.query_params.get("cart_id")
    data = CartItems.objects.filter(id=cartitem_id).values()
    return Response(data)