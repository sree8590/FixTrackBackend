from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import (
    RegisterSerializer,
    LoginSerializer,
    TechnicianCreateSerializer
)
from .permissions import IsAdmin


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer


class AdminUserListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def get_queryset(self):
        return User.objects.select_related('profile').all()

    def list(self, request, *args, **kwargs):
        users = self.get_queryset()

        data = [
            {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'role': user.profile.role,
                'is_active': user.is_active,
            }
            for user in users
        ]

        return Response(data)


class AdminCreateTechnicianView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = TechnicianCreateSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
