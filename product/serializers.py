from rest_framework.serializers import ModelSerializer
from .models import Product,Category


class PostSerializer(ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"
        read_only_fields=["customer"]
class GetSerializer(ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"

class CategorySerializer(ModelSerializer):
    class Meta:
        model=Category
        fields = "__all__"