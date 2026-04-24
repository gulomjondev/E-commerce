from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User, Address


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['phone_number', 'email', 'password', 'confirm_password']

    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError("Parollar mos emas!")
        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        user = User.objects.create_user(
            phone_number=validated_data['phone_number'],
            email=validated_data['email'],
            password=validated_data['password'],
        )
        return user


class LoginSerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        phone_number = data['phone_number']
        password = data['password']

        user = authenticate(username=phone_number, password=password)

        if not user:
            raise serializers.ValidationError(
                "Phone number or password is incorrect!"
            )
        if not user.is_active:
            raise serializers.ValidationError("User is not active!")

        data['user'] = user
        return data


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'phone_number',
            'email',
            'user_role',
            'user_photo',
            'is_verified'
        ]
        read_only_fields = ['user_role', 'is_verified']


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = [
            'id', 'title', 'city', 'district',
            'street', 'house_number', 'apartment_number',
            'zip_code', 'is_default'
        ]

    def create(self, validated_data):

        user = self.context['request'].user
        address = Address.objects.create(
            user=user,
            **validated_data
        )
        return address