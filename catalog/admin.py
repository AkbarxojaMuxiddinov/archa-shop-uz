from django import forms
from django.contrib import admin
from django.contrib.auth.models import Group
from django.db import models
from django.utils.html import format_html

from .models import Category, Company, HomeLink, Product, ProductImage, height_in_cm
from .widgets import ImagePreviewInput


class ImageAdmin(admin.ModelAdmin):
    formfield_overrides = {models.ImageField: {"widget": ImagePreviewInput}}

    @admin.display(description="Rasm")
    def thumbnail(self, obj):
        image = getattr(obj, "image", None) or getattr(obj, "logo", None)
        if not image:
            return "—"
        return format_html('<img class="admin-thumb" src="{}" alt="">', image.url)

    def changelist_view(self, request, extra_context=None):
        return super().changelist_view(request, {"title": self.model._meta.verbose_name_plural, **(extra_context or {})})


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    formfield_overrides = {models.ImageField: {"widget": ImagePreviewInput}}


@admin.register(Category)
class CategoryAdmin(ImageAdmin):
    list_display = ("thumbnail", "name", "is_active")
    list_display_links = ("thumbnail", "name")
    list_editable = ("is_active",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


class ProductForm(forms.ModelForm):
    height = forms.CharField(
        label="O‘simlik bo‘yi (sm)", required=False, max_length=100,
        help_text="Masalan, 170 sm uchun 170 kiriting. 1,7 m ham qabul qilinadi.",
    )

    class Meta:
        model = Product
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        cm = height_in_cm(self.instance.height)
        if cm:
            self.initial["height"] = format(cm.normalize(), "f")

    def clean_height(self):
        value = self.cleaned_data["height"]
        if not value:
            return value
        if value[-1].isdigit():
            value += " sm"
        cm = height_in_cm(value)
        if cm is None or not 0 < cm <= 100000 or cm.as_tuple().exponent < -2:
            raise forms.ValidationError("Bo‘yni 170 yoki 1,7 m shaklida kiriting.")
        return format(cm.normalize(), "f") + " sm"


@admin.register(Product)
class ProductAdmin(ImageAdmin):
    form = ProductForm
    list_display = ("thumbnail", "name", "category", "price", "currency", "available", "is_active")
    list_display_links = ("thumbnail", "name")
    list_editable = ("available", "is_active")
    list_filter = ("category", "available", "is_active")
    search_fields = ("name", "name_ru", "description")
    prepopulated_fields = {"slug": ("name",)}
    inlines = (ProductImageInline,)
    fieldsets = (
        ("Mahsulot", {"fields": (("name", "name_ru"), "slug", "category", "image")}),
        ("Narx va xususiyatlar", {"fields": ("price", "currency", "height", "person_height", ("origin", "origin_ru"), "available")}),
        ("Tavsif va parvarish", {"fields": ("description", "description_ru", "care")}),
        ("Saytda ko‘rsatish", {"fields": ("is_active", "is_featured")}),
    )


@admin.register(HomeLink)
class HomeLinkAdmin(ImageAdmin):
    list_display = ("thumbnail", "title", "action", "position", "is_active")
    list_display_links = ("thumbnail", "title")
    list_editable = ("position", "is_active")
    fieldsets = (
        ("Tugma", {"fields": (("title", "title_ru"), ("subtitle", "subtitle_ru"))}),
        ("Bosilganda", {"fields": ("action", "url")}),
        ("Ko‘rinish", {"fields": ("image", "highlight", "position", "is_active")}),
    )


@admin.register(Company)
class CompanyAdmin(ImageAdmin):
    list_display = ("thumbnail", "name", "phone", "working_hours")
    fieldsets = (
        ("Asosiy", {"fields": ("name", "logo", "favicon", "about")}),
        ("Aloqa", {"fields": (("phone", "second_phone"), "address", "working_hours")}),
        ("Ijtimoiy tarmoqlar va xarita", {"fields": ("instagram_url", "telegram_url", "youtube_url", "map_url")}),
    )

    def has_add_permission(self, request):
        return not Company.objects.exists() and super().has_add_permission(request)

    def has_delete_permission(self, request, obj=None):
        return False


admin.site.unregister(Group)
admin.site.site_header = "Nodir Archa"
admin.site.site_title = "Nodir Archa"
admin.site.index_title = "Boshqaruv paneli"
