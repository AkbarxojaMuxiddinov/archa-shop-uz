from rest_framework import serializers

from .models import Category, Company, Product, ProductImage, Project, ProjectImage, Reel, Service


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
        fields = ("id", "category", "name_ru", "description_ru", "origin", "origin_ru", "available", "name", "slug", "description", "image", "images", "price", "height", "care", "is_featured")


class ProjectImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectImage
        fields = ("id", "image", "caption")


class ProjectSerializer(serializers.ModelSerializer):
    images = ProjectImageSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = ("id", "title", "title_ru", "slug", "description", "image", "before_image", "images", "location", "completed_at", "instagram_url")


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ("id", "title", "description", "image")


class ReelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reel
        fields = ("id", "title", "cover", "url")


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ("name", "about", "homepage_project", "logo", "hero_image", "mobile_hero_image", "homepage_image_2", "homepage_image_3", "favicon", "phone", "second_phone", "address", "working_hours", "instagram_url", "telegram_url", "youtube_url", "map_url")
