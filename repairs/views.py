
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.decorators import action
from rest_framework.response import Response

from django.contrib.auth.models import User

from .models import Repair, RepairStatusHistory
from .serializers import RepairSerializer, RepairStatusHistorySerializer
from accounts.permissions import IsCustomer, IsAdmin, IsTechnician


class RepairViewSet(viewsets.ModelViewSet):
    serializer_class = RepairSerializer
    permission_classes = [IsAuthenticated, IsCustomer]

    def get_queryset(self):
        return Repair.objects.filter(
            product__owner=self.request.user
        )

    def perform_create(self, serializer):
        product = serializer.validated_data['product']

        if product.owner != self.request.user:
            raise PermissionDenied(
                "You cannot request repairs for another customer's product."
            )

        serializer.save()


class AdminRepairViewSet(viewsets.ModelViewSet):
    queryset = Repair.objects.all()
    serializer_class = RepairSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    @action(detail=True, methods=['patch'])
    def assign_technician(self, request, pk=None):
        repair = self.get_object()

        technician_id = request.data.get('technician_id')

        try:
            technician = User.objects.get(
                id=technician_id,
                profile__role='TECHNICIAN'
            )
        except (User.DoesNotExist, ValueError, TypeError):
            return Response(
                {'error': 'Invalid technician.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        old_status = repair.status

        repair.technician = technician
        repair.status = 'ASSIGNED'
        repair.save()

        if old_status != repair.status:
            RepairStatusHistory.objects.create(
                repair=repair,
                status=repair.status,
                updated_by=request.user,
                notes="Technician assigned by admin."
            )

        return Response(
            RepairSerializer(repair).data,
            status=status.HTTP_200_OK
        )
    @action(detail=False, methods=['get'])
    def technicians(self, request):
        technicians = User.objects.filter(
           profile__role='TECHNICIAN'
        ).values(
          'id',
          'username',
          'first_name',
          'last_name'
        )

        return Response(list(technicians))

class TechnicianRepairViewSet(viewsets.ModelViewSet):
    serializer_class = RepairSerializer
    permission_classes = [IsAuthenticated, IsTechnician]
    http_method_names = ['get', 'patch', 'head', 'options']

    def get_queryset(self):
        return Repair.objects.filter(
            technician=self.request.user
        )

    
    def perform_update(self, serializer):
        repair = serializer.instance
        old_status = repair.status

        new_status = self.request.data.get('status')

        if new_status is not None:
            valid_statuses = ['IN_PROGRESS', 'COMPLETED']

            if new_status not in valid_statuses:
                raise ValidationError({
                   'status': 'Technicians can only update repairs to IN_PROGRESS or COMPLETED.'
                })

            serializer.save(status=new_status)

            if old_status != repair.status:
                RepairStatusHistory.objects.create(
                   repair=repair,
                   status=repair.status,
                   updated_by=self.request.user,
                   notes="Repair status updated by technician."
                )
        else:
            serializer.save()


class RepairStatusHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = RepairStatusHistorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        repair_id = self.kwargs.get('repair_pk')

        return RepairStatusHistory.objects.filter(
            repair_id=repair_id,
            repair__product__owner=self.request.user
        ).order_by('created_at')


class TechnicianRepairStatusHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = RepairStatusHistorySerializer
    permission_classes = [IsAuthenticated, IsTechnician]

    def get_queryset(self):
        repair_id = self.kwargs.get('repair_pk')

        return RepairStatusHistory.objects.filter(
            repair_id=repair_id,
            repair__technician=self.request.user
        ).order_by('created_at')
