from django.shortcuts import get_object_or_404
from rest_framework.generics import RetrieveAPIView
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Q
from .ai_service import ask_gemini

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


class AssistantView(APIView):
    def post(self, request):
        question = request.data.get("question")

        if not isinstance(question, str) or not question.strip():
            return Response(
                {"error": "Savolingizni yozing."},
                status=400,
            )

        question = question.strip()

        if len(question) > 500:
            return Response(
                {"error": "Savol 500 belgidan oshmasin."},
                status=400,
            )

        products = list(
            Product.objects.filter(
                is_active=True,
                category__is_active=True,
            )
            .select_related("category")
            .order_by("name")[:40]
        )

        catalog = [
            {
                "name": product.name,
                "name_ru": product.name_ru,
                "category": product.category.name,
                "description": product.description[:1500],
                "height": product.height,
                "price": (
                    str(product.price)
                    if product.price is not None
                    else None
                ),
                "available": product.available,
                "care": product.care,
            }
            for product in products
        ]

        try:
            answer = ask_gemini(question, catalog)
        except ValueError as error:
            return Response(
                {"error": str(error)},
                status=503,
            )

        return Response({
            "answer": answer,
            "products": [],
        })