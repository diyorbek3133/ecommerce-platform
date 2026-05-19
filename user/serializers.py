from rest_framework import serializers
from .models import User
from rest_framework.authentication import authenticate


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ["username","password"]
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if not user:
            raise serializers.ValidationError({"msg": "username or password error"})
        data["user"]=user
        return data
    
class GetSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username","role"]
