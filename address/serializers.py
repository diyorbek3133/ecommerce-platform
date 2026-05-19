from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from .models import City,PickupPoint
import re

class CitySerializer(ModelSerializer):
    class Meta:
        model = City
        fields = ["id","name"]
        read_only_fields = ["user"]
    
    def validate_name(self, data):
        pattern = re.compile(r"^[A-Z][a-z]+$")
        if not pattern.match(str(data)):
            raise serializers.ValidationError({"msg":"1-harf katta bulishi kerak"})
        return data

class PickuPointSerializer(ModelSerializer):
    class Meta:
        model = PickupPoint
        fields = ["id","city","address","map_url"]

    def validate_map_url(self,value):
        pattern = re.compile(r"(https|http).+")

        if not pattern.match(str(value)):
            raise serializers.ValidationError({"msg": "this is not starting with http ot https"})
        return value
    
class CityGETSerializer(ModelSerializer):
    class Meta:
        model = City
        fields = ["name"]

class PickuPointGETSerializer(ModelSerializer):
    class Meta:
        model = PickupPoint
        fields = ["address","map_url"]