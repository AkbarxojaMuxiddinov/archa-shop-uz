from django.contrib import admin
from django.db import models
from django.utils.html import format_html

from .widgets import ImagePreviewInput

from .models import Category, Company, Product, ProductImage, Project, ProjectImage, Reel, Service


class ImageAdmin(admin.ModelAdmin):
    formfield_overrides = {models.ImageField: {"widget": ImagePreviewInput}}

    @admin.display(description="Rasm")
    def thumbnail(self, obj):
        image = getattr(obj, "image", None) or getattr(obj, "cover", None) or getattr(obj, "logo", None)
        if not image:
            return "—"
        return format_html('<img class="admin-thumb" src="{}" alt="">', image.url)

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        field = super().formfield_for_dbfield(db_field, request, **kwargs)
        labels = {
            "name": "Nomi", "name_ru": "Ruscha nomi", "title": "Sarlavha",
            "title_ru": "Ruscha sarlavha", "description": "Tavsif",
            "description_ru": "Ruscha tavsif", "image": "Asosiy rasm",
            "price": "Narxi", "height": "Bo‘yi", "origin": "Kelib chiqishi",
            "origin_ru": "Kelib chiqishi (ruscha)", "care": "Parvarish",
            "category": "Kategoriya", "is_active": "Saytda ko‘rsatish",
            "is_featured": "Tavsiya etish", "available": "Sotuvda bor",
            "logo": "Logotip", "hero_image": "Kollaj 1 — chapdagi katta rasm",
            "homepage_image_2": "Kollaj 2 — o‘ng tepadagi rasm",
            "homepage_image_3": "Kollaj 3 — o‘ng pastdagi rasm",
            "mobile_hero_image": "Telefon uchun birinchi rasm",
            "homepage_project": "Bosh sahifadagi loyiha", "location": "Manzil yoki maydon",
            "about": "Biz haqimizda", "address": "Manzil",
            "phone": "Telefon", "second_phone": "Ikkinchi telefon",
            "working_hours": "Ish vaqti", "completed_at": "Tugallangan sana",
        }
        if field and db_field.name in labels:
            field.label = labels[db_field.name]
        return field


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    formfield_overrides = {models.ImageField: {"widget": ImagePreviewInput}}


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
    formfield_overrides = {models.ImageField: {"widget": ImagePreviewInput}}


@admin.register(Category)
class CategoryAdmin(ImageAdmin):
    list_display = ("thumbnail", "name", "slug", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(ImageAdmin):
    list_display = ("thumbnail", "name", "category", "price", "is_featured", "is_active")
    list_filter = ("category", "is_active", "is_featured")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    inlines = (ProductImageInline,)
    fieldsets = (
        ("Mahsulot", {"fields": ("name", "name_ru", "slug", "category", "image")}),
        ("Narx va xususiyatlar", {"fields": ("price", "height", "origin", "origin_ru", "available")}),
        ("Tavsif va parvarish", {"fields": ("description", "description_ru", "care")}),
        ("Saytda ko‘rsatish", {"fields": ("is_active", "is_featured")}),
    )



@admin.register(Project)
class ProjectAdmin(ImageAdmin):
    list_display = ("thumbnail", "title", "location", "completed_at", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "location")
    prepopulated_fields = {"slug": ("title",)}
    inlines = (ProjectImageInline,)
    fieldsets = (
        ("Loyiha", {"fields": ("title", "title_ru", "slug", "location", "completed_at", "is_active")}),
        ("Oldin va keyin", {"fields": (("before_image", "image"),)}),
        ("Tavsif va video", {"fields": ("description", "instagram_url")}),
    )



@admin.register(Service)
class ServiceAdmin(ImageAdmin):
    list_display = ("thumbnail", "title", "position", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title",)


@admin.register(Reel)
class ReelAdmin(ImageAdmin):
    list_display = ("thumbnail", "title", "position", "is_active")
    list_editable = ("position", "is_active")


@admin.register(Company)
class CompanyAdmin(ImageAdmin):
    list_display = ("thumbnail", "name", "phone", "working_hours")

    fieldsets = (
        ("Bosh sahifa — uchta rasm", {"fields": ("hero_image", "homepage_image_2", "homepage_image_3", "homepage_project")}),
        ("Logotip va mobil ko‘rinish", {"fields": ("logo", "mobile_hero_image", "favicon")}),
        ("Kompaniya", {"fields": ("name", "about")}),
        ("Aloqa ma’lumotlari", {"fields": ("phone", "second_phone", "address", "working_hours")}),
        ("Ijtimoiy tarmoqlar va xarita", {"fields": ("instagram_url", "telegram_url", "youtube_url", "map_url")}),
    )

    def has_add_permission(self, request):
        return not Company.objects.exists() and super().has_add_permission(request)


admin.site.site_header = "Nodir Archa"
admin.site.site_title = "Nodir Archa"
admin.site.index_title = "Boshqaruv paneli"
