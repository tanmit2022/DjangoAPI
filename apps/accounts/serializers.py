

from rest_framework import serializers
from .models import User

class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['phone', 'first_name', 'last_name', 'city', 'password', 'created_at']
        read_only_fields = ['created_at']

    def create(self, validated_data):
        user = User.objects.create_user(
            phone=validated_data['phone'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
            city=validated_data['city'],
            password=validated_data['password']
        )
        return user


class LoginSerializer(serializers.Serializer):
    phone = serializers.CharField()
    password = serializers.CharField(write_only=True)

class UserDetailSerializer(serializers.ModelSerializer):
    # password = serializers.CharField(write_only=True)
    created_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = User
        # fields = "__all__"
        fields = ['phone', 'first_name', 'last_name', 'city', 'created_at']
        # Notice: no password field here

class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)

    # def validate_new_password(self, value):
    #     if len(value) < 6:
    #         raise serializers.ValidationError("New password must be at least 6 characters long.")
    #     return value
    


class ForgotPasswordSerializer(serializers.Serializer):
    phone = serializers.CharField(required=True)



class ResetPasswordSerializer(serializers.Serializer):
    phone = serializers.CharField(required=True)
    code = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)

class ResendOTPSerializer(serializers.Serializer):
    phone = serializers.CharField(required=True)   