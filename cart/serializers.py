from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from product.models import Product,Category
from .models import Cart,CartItems
from django.db.models import F,Sum

class ProductGetSerializer(ModelSerializer):
    class Meta:
        model = Product
        exclude = ["customer","category"]


class CategoryGetSerializer(ModelSerializer):
    products = ProductGetSerializer(source ="product_set",read_only=True,many=True)
    class Meta:
        model = Category
        fields = ["id","name","image","products"]

class ProductGETSerializers(ModelSerializer):
    class Meta:
        model = Product
        exclude = ("description","stock","customer","category")


class CartItemSerializers(ModelSerializer):
    cart = serializers.PrimaryKeyRelatedField(read_only=True)
    product = ProductGETSerializers(read_only=True)
    total_sum = serializers.SerializerMethodField(read_only=True)
    class Meta:
        model = CartItems
        fields = "__all__"
    
    def validate_amount(self, value):
        id = self.context.get("pk")
        if value>CartItems.objects.get(id=id).product.stock:
            raise serializers.ValidationError({"msg": "lack of product's amount"})
        return value

    def get_total_sum(self,obj):
        return obj.cart.items.aggregate(total = Sum(
            F("product__price") * F("amount")
        ))["total"] or 0

class CartItemSerializerss(ModelSerializer):
    cart = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = CartItems
        fields = "__all__"
