from django.core.validators import MinValueValidator
from django.db import models


class Category(models.Model):
    name_ru = models.CharField(max_length=200, blank=True)
    name = models.CharField(max_length=100)
    image = models.ImageField("Kategoriya rasmi", upload_to="categories/", blank=True)
    slug = models.SlugField(unique=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Product(models.Model):
    name_ru = models.CharField(max_length=200, blank=True)
    description_ru = models.TextField(blank=True)
    origin = models.CharField(max_length=200, blank=True)
    origin_ru = models.CharField(max_length=200, blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    image = models.ImageField(upload_to="products/")
    price = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True, validators=[MinValueValidator(0)])
    height = models.CharField(max_length=100, blank=True)
    available = models.BooleanField(default=True)
    care = models.TextField(blank=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="products/gallery/")
    caption = models.CharField(max_length=150, blank=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.product.name


class Project(models.Model):
    title_ru = models.CharField(max_length=200, blank=True)
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    image = models.ImageField(upload_to="projects/")
    before_image = models.ImageField("Oldin rasmi", upload_to="projects/before/", blank=True)
    location = models.CharField(max_length=200, blank=True)
    completed_at = models.DateField(blank=True, null=True)
    instagram_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]

    def __str__(self):
        return self.title


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="projects/gallery/")
    caption = models.CharField(max_length=150, blank=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.project.title


class Service(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(upload_to="services/", blank=True)
    position = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["position", "id"]

    def __str__(self):
        return self.title


class Reel(models.Model):
    title = models.CharField("Nomi", max_length=150)
    cover = models.ImageField("Muqova rasmi", upload_to="reels/")
    url = models.URLField("Video havolasi")
    position = models.PositiveIntegerField("Tartib", default=0)
    is_active = models.BooleanField("Ko‘rsatish", default=True)

    class Meta:
        ordering = ["position", "id"]
        verbose_name_plural = "Bizning Reels"

    def __str__(self):
        return self.title


class Company(models.Model):
    name = models.CharField(max_length=150, default="Nodir Archa")
    about = models.TextField()
    logo = models.ImageField(upload_to="company/", blank=True)
    homepage_project = models.ForeignKey(Project, verbose_name="Bosh sahifadagi loyiha", on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={"is_active": True})
    hero_image = models.ImageField("Bosh sahifa rasmi", upload_to="company/", blank=True)
    mobile_hero_image = models.ImageField("Telefon uchun bosh rasm", upload_to="company/", blank=True)
    homepage_image_2 = models.ImageField("Bosh sahifa 2-rasm", upload_to="company/", blank=True)
    homepage_image_3 = models.ImageField("Bosh sahifa 3-rasm", upload_to="company/", blank=True)
    favicon = models.ImageField("Brauzer belgisi", upload_to="company/", blank=True)
    phone = models.CharField(max_length=30)
    second_phone = models.CharField(max_length=30, blank=True)
    address = models.CharField(max_length=255)
    working_hours = models.CharField(max_length=150)
    instagram_url = models.URLField(blank=True)
    telegram_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    map_url = models.URLField(blank=True)

    class Meta:
        verbose_name_plural = "Company"

    def __str__(self):
        return self.name
