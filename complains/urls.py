from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ComplainViewSet, TipViewSet

# Create a router and register viewsets
router = DefaultRouter()
router.register(r'complains', ComplainViewSet)
router.register(r'tips', TipViewSet)

urlpatterns = [
    path('', include(router.urls)),
]