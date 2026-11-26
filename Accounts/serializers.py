from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        password=serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})
        model = User
        fields = ['id', 'email', 'phone_number', 'name', 'password']


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

