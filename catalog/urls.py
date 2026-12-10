from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AssistantView, CategoryViewSet, CompanyView, ProductViewSet

router = DefaultRouter()
router.register("categories", CategoryViewSet)
router.register("products", ProductViewSet, basename="product")

urlpatterns = [
    path("company/", CompanyView.as_view(), name="company"),
    path("assistant/", AssistantView.as_view(), name="assistant"),
    path("", include(router.urls)),
]
