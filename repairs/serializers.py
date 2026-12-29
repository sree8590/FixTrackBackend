
from rest_framework import serializers
from .models import Repair, RepairStatusHistory


class RepairSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(
        source='product.product_name',
        read_only=True
    )
    serial_number = serializers.CharField(
        source='product.serial_number',
        read_only=True
    )
    technician_name = serializers.CharField(
        source='technician.username',
        read_only=True
    )

    class Meta:
        model = Repair
        fields = [
            'id',
            'product',
            'product_name',
            'serial_number',
            'technician',
            'technician_name',
            'issue_title',
            'issue_description',
            'status',
            'requested_at',
            'updated_at'
        ]
        read_only_fields = [
            'id',
            'technician',
            'status',
            'requested_at',
            'updated_at'
        ]


class RepairStatusHistorySerializer(serializers.ModelSerializer):
    updated_by_name = serializers.CharField(
        source='updated_by.username',
        read_only=True
    )

    class Meta:
        model = RepairStatusHistory
        fields = [
            'id',
            'repair',
            'status',
            'updated_by',
            'updated_by_name',
            'notes',
            'created_at'
        ]
        read_only_fields = [
            'id',
            'updated_by',
            'created_at'
        ]
