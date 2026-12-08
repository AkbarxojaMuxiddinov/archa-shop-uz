from django.shortcuts import render
from .models import Category, Company, Product, Project, Reel
from .serializers import CompanySerializer, ProductSerializer, ProjectSerializer, ReelSerializer


def homepage(request):
    company = Company.objects.first()
    products = list(ProductSerializer(
        Product.objects.filter(is_active=True, category__is_active=True)
        .select_related("category").prefetch_related("images"), many=True
    ).data)
    categories = {}
    for product in products:
        category = product["category"]
        group = categories.setdefault(category["id"], {**category, "count": 0})
        group["count"] += 1
        height = product["height"].lower().replace(",", ".")
        try:
            amount = float(height.split()[0])
            product["cm"] = amount if "sm" in height or "cm" in height else amount * 100
        except (ValueError, IndexError):
            product["cm"] = 0
    projects = ProjectSerializer(Project.objects.filter(is_active=True).prefetch_related("images"), many=True).data
    featured = next((p for p in projects if company and p["id"] == company.homepage_project_id), None)
    return render(request, "index.html", {
        "c": CompanySerializer(company).data if company else {},
        "products": products,
        "categories": categories.values(),
        "projects": projects,
        "featured": featured,
        "reels": ReelSerializer(Reel.objects.filter(is_active=True), many=True).data,
    })
