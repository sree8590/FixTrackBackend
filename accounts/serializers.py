from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import UserProfile


class RegisterSerializer(serializers.ModelSerializer):

    phone = serializers.CharField(
        max_length=15,
        required=False,
        allow_blank=True,
        write_only=True
    )

    class Meta:
        model = User

        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'password',
            'phone'
        ]

        extra_kwargs = {
            'password': {'write_only': True},
            'email': {'required': True}
        }

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )
        return value

    def validate_password(self, value):
        validate_password(value)
        return value

    def create(self, validated_data):

        phone = validated_data.pop('phone', '')

        user = User.objects.create_user(**validated_data)

        user.profile.phone = phone
        user.profile.save(update_fields=['phone'])

        return user

class LoginSerializer(TokenObtainPairSerializer):

    def validate(self, attrs):
        data = super().validate(attrs)

        profile, created = UserProfile.objects.get_or_create(
            user=self.user,
            defaults={
                'role': 'ADMIN' if self.user.is_superuser else 'CUSTOMER'
            }
        )

        data['user'] = {
            'id': self.user.id,
            'username': self.user.username,
            'email': self.user.email,
            'first_name': self.user.first_name,
            'last_name': self.user.last_name,
            'role': profile.role
        }

        return data


class TechnicianCreateSerializer(serializers.ModelSerializer):

    phone = serializers.CharField(
        max_length=15,
        required=False,
        allow_blank=True
    )

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'password',
            'phone'
        ]

        extra_kwargs = {
            'password': {'write_only': True},
            'email': {'required': True}
        }

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "This email is already registered."
            )
        return value

    def validate_password(self, value):
        validate_password(value)
        return value

    def create(self, validated_data):

        phone = validated_data.pop('phone', '')

        user = User.objects.create_user(**validated_data)

        UserProfile.objects.update_or_create(
            user=user,
            defaults={
                'role': 'TECHNICIAN',
                'phone': phone
            }
        )

        return user