
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Product
from .serializers import ProductSerializer
from accounts.permissions import IsCustomer
from .models import Warranty
from .serializers import WarrantySerializer


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, IsCustomer]

    def get_queryset(self):
        return Product.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class WarrantyViewSet(viewsets.ModelViewSet):
    serializer_class = WarrantySerializer
    permission_classes = [IsAuthenticated, IsCustomer]

    def get_queryset(self):
        return Warranty.objects.filter(
            product__owner=self.request.user
        )

    def perform_create(self, serializer):
        product = serializer.validated_data['product']

        if product.owner != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied(
                "You cannot add warranty details for another customer's product."
            )

        serializer.save()

