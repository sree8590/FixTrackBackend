
from rest_framework import serializers
from .models import Product, Warranty


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'id',
            'product_name',
            'brand',
            'model_number',
            'serial_number',
            'registered_at'
        ]
        read_only_fields = ['id', 'registered_at']



class WarrantySerializer(serializers.ModelSerializer):
    status = serializers.ReadOnlyField()

    class Meta:
        model = Warranty
        fields = [
            'id',
            'product',
            'purchase_date',
            'warranty_duration_months',
            'warranty_expiry_date',
            'purchase_invoice',
            'status'
        ]
        read_only_fields = [
            'id',
            'warranty_expiry_date',
            'status'
        ]
