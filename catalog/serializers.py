from rest_framework import serializers

from .models import Category, Company, Product, ProductImage


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ("id", "name", "name_ru", "slug", "image")


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ("id", "image", "caption")


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = ("id", "category", "name", "name_ru", "slug", "description", "description_ru", "origin", "origin_ru", "available", "image", "images", "price", "currency", "person_height", "height", "care", "is_featured")


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ("name", "about", "logo", "favicon", "phone", "second_phone", "address", "working_hours", "instagram_url", "telegram_url", "youtube_url", "map_url")
