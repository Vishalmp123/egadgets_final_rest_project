from rest_framework import serializers
from api.models import *
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=["first_name","last_name","email","username","password"]
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model=Reviwew
        fields="__all__"
        read_only_fields=["product","user","created_at"]
    
class ProductSerializer(serializers.ModelSerializer):
    reviews=ReviewSerializer(many=True,read_only=True)
    class Meta:
        model=Product
        fields="__all__"


class Cartserializer(serializers.ModelSerializer):
    product=ProductSerializer(read_only=True)
    class Meta:
        model=Cart
        fields="__all__"
        read_only_fields=["product","user","created_at"]


class OrderSerializer(serializers.ModelSerializer):
    product=ProductSerializer(read_only=True)
    class Meta:
        model=Order
        fields="__all__"
        read_only_fields=["product","user","created_at","status"]

