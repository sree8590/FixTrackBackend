
from rest_framework.routers import DefaultRouter
from .views import (
    RepairViewSet,
    AdminRepairViewSet,
    TechnicianRepairViewSet,
    RepairStatusHistoryViewSet,
    TechnicianRepairStatusHistoryViewSet
)
from django.urls import path

router = DefaultRouter()

router.register('repairs', RepairViewSet, basename='repair')
router.register('admin/repairs', AdminRepairViewSet, basename='admin-repair')
router.register('technician/repairs', TechnicianRepairViewSet, basename='technician-repair')

urlpatterns = router.urls

urlpatterns += [
    path(
        'repairs/<int:repair_pk>/history/',
        RepairStatusHistoryViewSet.as_view({'get': 'list'}),
        name='repair-history'
    ),
    path(
    'technician/repairs/<int:repair_pk>/history/',
    TechnicianRepairStatusHistoryViewSet.as_view({'get': 'list'}),
    name='technician-repair-history'
),
]
