
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, WarrantyViewSet

router = DefaultRouter()

router.register('products', ProductViewSet, basename='product')
router.register('warranties', WarrantyViewSet, basename='warranty')

urlpatterns = router.urls
