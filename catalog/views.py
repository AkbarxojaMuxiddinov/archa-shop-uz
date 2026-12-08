from django.shortcuts import get_object_or_404
from rest_framework.generics import RetrieveAPIView
from rest_framework.viewsets import ReadOnlyModelViewSet

from .models import Category, Company, Product, Project, Reel, Service
from .serializers import CategorySerializer, CompanySerializer, ProductSerializer, ProjectSerializer, ReelSerializer, ServiceSerializer


class CategoryViewSet(ReadOnlyModelViewSet):
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer
    lookup_field = "slug"
    search_fields = ["name"]
    ordering_fields = ["name"]


class ProductViewSet(ReadOnlyModelViewSet):
    serializer_class = ProductSerializer
    lookup_field = "slug"
    search_fields = ["name", "description"]
    ordering_fields = ["name", "price", "created_at"]

    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True, category__is_active=True).select_related("category").prefetch_related("images")
        category = self.request.query_params.get("category")
        if category:
            queryset = queryset.filter(category__slug=category)
        if self.request.query_params.get("featured") == "true":
            queryset = queryset.filter(is_featured=True)
        return queryset


class ProjectViewSet(ReadOnlyModelViewSet):
    queryset = Project.objects.filter(is_active=True).prefetch_related("images")
    serializer_class = ProjectSerializer
    lookup_field = "slug"
    search_fields = ["title", "description", "location"]
    ordering_fields = ["title", "completed_at", "created_at"]


class ServiceViewSet(ReadOnlyModelViewSet):
    queryset = Service.objects.filter(is_active=True)
    serializer_class = ServiceSerializer
    search_fields = ["title", "description"]
    ordering_fields = ["position", "title"]


class ReelViewSet(ReadOnlyModelViewSet):
    queryset = Reel.objects.filter(is_active=True)
    serializer_class = ReelSerializer
    ordering_fields = ["position"]


class CompanyView(RetrieveAPIView):
    serializer_class = CompanySerializer

    def get_object(self):
        return get_object_or_404(Company, pk=Company.objects.values_list("pk", flat=True).first())
