from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.generics import RetrieveAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ReadOnlyModelViewSet
from PIL import Image, UnidentifiedImageError

from .ai_service import ask_gemini
from .models import Category, Company, Product
from .serializers import CategorySerializer, CompanySerializer, ProductSerializer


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


class CompanyView(RetrieveAPIView):
    serializer_class = CompanySerializer

    def get_object(self):
        return get_object_or_404(Company, pk=Company.objects.values_list("pk", flat=True).first())


class AssistantView(APIView):
    def post(self, request):
        question = request.data.get("question")
        if not isinstance(question, str) or not question.strip():
            return Response({"error": "Savolingizni yozing."}, status=400)
        question = question.strip()
        if len(question) > 500:
            return Response({"error": "Savol 500 belgidan oshmasin."}, status=400)


        image = request.FILES.get("image")
        image_mime = None

        if image is not None:
            if image.size > 4 * 1024 * 1024:
                return Response({"error": "Rasm 4 mb dan oshmasin."}, status=400)

            formats = {"JPEG":  "image/jpeg", "PNG": "image/png", "WEBP": "image/webp"}


            try:
                with Image.open(image) as photo:
                    image_mime = formats.get(photo.format)
                    if image_mime is None:
                        return Response({"error": "JPG, PNG yoki WebP rasm tanlang."},status=400)
                    if photo.width * photo.height > 25_000_000:
                        return Response({"error": "Rasm o‘lchamini kichraytirib yuboring."}, status=400)

                    photo.verify()
            except(UnidentifiedImageError, OSError, ValueError, SyntaxError, Image.DecompressionBombError):
                return Response({"error": "Rasmni o‘qib bo‘lmadi."}, status=400)

            image.seek(0)



        products = Product.objects.filter(is_active=True, category__is_active=True).select_related("category").order_by("name")[:40]
        catalog = [
            {
                "name": product.name,
                "name_ru": product.name_ru,
                "category": product.category.name,
                "description": product.description[:1500],
                "height": product.height,
                "currency": product.currency,
                "price": str(product.price) if product.price is not None else None,
                "available": product.available,
                "care": product.care,
            }
            for product in products
        ]

        try:
            answer = ask_gemini(question, catalog, image, image_mime)
        except ValueError as error:
            return Response({"error": str(error)}, status=503)
        return Response({"answer": answer, "products": []})
