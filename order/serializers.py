from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from .models import Order,OrderItems
from cart.models import CartItems,Cart
from product.models import Product
from django.db import transaction
from django.db.models import Sum,F,Count
from address.serializers import CityGETSerializer,PickuPointGETSerializer


class OrderSerializer(ModelSerializer):
    class Meta:
        model = Order
        fields = "__all__"
        read_only_fields = ["user"]
   
    def create(self, validated_data):
        request = self.context.get("request")


        cart = Cart.objects.get(owner=request.user)
        if not cart.items.exists():
            raise serializers.ValidationError({"msg": "cart bush"})
        cartitems = CartItems.objects.filter(cart__owner=request.user)

        price=CartItems.objects.filter(cart__owner=request.user).aggregate(
            total_sum=Sum(F("product__price") * F("amount"))
        )["total_sum"] or 0
     
        with transaction.atomic():

            order = Order.objects.create(
                user = request.user,
                price = price,
                **validated_data
            )

            for item in cartitems:
               
                Product.objects.filter(id=item.product.id).update(
                    stock=F("stock")-item.amount
                )
        
                OrderItems.objects.create(
                    order=order,
                    product = item.product,
                    price = item.product.price,
                    amount = item.amount
                )


            cartitems.delete()
        return order

class ProductGETSerializer(ModelSerializer):
    class Meta:
        model = Product
        fields =["image","name","price"]

class OrderItemsGetSerializer(ModelSerializer):
    product = ProductGETSerializer()
    class Meta:
        model = OrderItems
        fields = "__all__"

class OrderGetSerializer(ModelSerializer):
    user_name = serializers.CharField(source = "user.username")
    city = CityGETSerializer()
    pickupoint = PickuPointGETSerializer()
    items = OrderItemsGetSerializer(many=True)
    status = serializers.CharField(source='get_status_display')
    class Meta:
        model = Order
        fields = ["id","user_name","phone","status","price","payment","city","pickupoint","items"]



class OrderPatchSerializer(ModelSerializer):
    class Meta:
        model = Order
        fields = "__all__"
    
    def update(self, instance, validated_data):
        status = validated_data.get("status")
        if instance.status =="p" and status!="c":
                raise serializers.ValidationError({"msg": "while pending , you just do cancel"})
        instance.status = status
        instance.save()
        return instance