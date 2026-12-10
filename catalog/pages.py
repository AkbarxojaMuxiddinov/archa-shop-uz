from django.shortcuts import render

from .models import Company, HomeLink, Product
from .serializers import CompanySerializer, ProductSerializer


def homepage(request):
    company = Company.objects.first()
    products = list(ProductSerializer(
        Product.objects.filter(is_active=True, category__is_active=True).select_related("category").prefetch_related("images"),
        many=True,
    ).data)
    categories = {}
    for product in products:
        category = product["category"]
        categories.setdefault(category["id"], {**category, "count": 0})["count"] += 1
        height = product["height"].lower().replace(",", ".")
        try:
            amount = float(height.split()[0])
            product["cm"] = amount if "sm" in height or "cm" in height else amount * 100
        except (ValueError, IndexError):
            product["cm"] = 0
    return render(request, "index.html", {
        "c": CompanySerializer(company).data if company else {},
        "products": products,
        "categories": categories.values(),
        "links": HomeLink.objects.filter(is_active=True),
    })
