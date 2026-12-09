from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CategoryViewSet, CompanyView, ProductViewSet, ProjectViewSet, ReelViewSet, ServiceViewSet,AssistantView


router = DefaultRouter()
router.register("categories", CategoryViewSet)
router.register("products", ProductViewSet, basename="product")
router.register("projects", ProjectViewSet)
router.register("services", ServiceViewSet)
router.register("reels", ReelViewSet)

urlpatterns = [
    path("company/", CompanyView.as_view(), name="company"),
    path("", include(router.urls)),
    path("assistant/", AssistantView.as_view(), name="assistant"),
]
