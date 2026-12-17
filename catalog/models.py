import re
from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class Category(models.Model):
    name = models.CharField("Nomi", max_length=100)
    name_ru = models.CharField("Ruscha nomi", max_length=200, blank=True)
    image = models.ImageField("Rasm", upload_to="categories/", blank=True)
    slug = models.SlugField("Havola nomi", unique=True)
    is_active = models.BooleanField("Saytda ko‘rsatish", default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

    def __str__(self):
        return self.name


def height_in_cm(value):
    match = re.fullmatch(r"\s*(\d+(?:[.,]\d+)?)\s*(sm|cm|см|m|м)?\s*", value.lower())
    if not match:
        return None
    amount = Decimal(match[1].replace(",", "."))
    if match[2] in ("sm", "cm", "см"):
        return amount
    return amount * 100


class Product(models.Model):
    name = models.CharField("Nomi", max_length=150)
    name_ru = models.CharField("Ruscha nomi", max_length=200, blank=True)
    slug = models.SlugField("Havola nomi", unique=True)
    category = models.ForeignKey(Category, verbose_name="Kategoriya", on_delete=models.PROTECT, related_name="products")
    image = models.ImageField("Asosiy rasm", upload_to="products/")
    price = models.DecimalField("Narxi", max_digits=12, decimal_places=2, blank=True, null=True, validators=[MinValueValidator(0)])
    currency = models.CharField(
        "Valyuta", max_length=3, choices=[("USD", "Dollar ($)"), ("UZS", "So‘m (UZS)")],
        default="USD", db_default="USD",
    )
    person_height = models.PositiveSmallIntegerField(
        "Odam bo‘yi (sm)", default=170, db_default=170, validators=[MinValueValidator(1)],
    )
    height = models.CharField("Bo‘yi", max_length=100, blank=True)
    origin = models.CharField("Kelib chiqishi", max_length=200, blank=True)
    origin_ru = models.CharField("Kelib chiqishi (ruscha)", max_length=200, blank=True)
    available = models.BooleanField("Sotuvda bor", default=True)
    description = models.TextField("Tavsif")
    description_ru = models.TextField("Ruscha tavsif", blank=True)
    care = models.TextField("Parvarish", blank=True)
    is_featured = models.BooleanField("Tavsiya etish", default=False)
    is_active = models.BooleanField("Saytda ko‘rsatish", default=True)
    created_at = models.DateTimeField("Qo‘shilgan sana", auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField("Rasm", upload_to="products/gallery/")
    caption = models.CharField("Izoh", max_length=150, blank=True)

    class Meta:
        ordering = ["id"]
        verbose_name = "Qo‘shimcha rasm"
        verbose_name_plural = "Qo‘shimcha rasmlar"

    def __str__(self):
        return self.product.name


class HomeLink(models.Model):
    ACTIONS = [
        ("catalog", "Katalog sahifasi"),
        ("ai", "AI bog‘bon oynasi"),
        ("contact", "Biz bilan aloqa sahifasi"),
        ("visit", "Manzilimiz (xarita)"),
        ("youtube", "YouTube (Sayt sozlamalaridagi havola)"),
        ("instagram", "Instagram (Sayt sozlamalaridagi havola)"),
        ("telegram", "Telegram (Sayt sozlamalaridagi havola)"),
        ("phone", "Qo‘ng‘iroq qilish"),
        ("url", "Boshqa havola"),
    ]
    title = models.CharField("Sarlavha", max_length=80)
    title_ru = models.CharField("Ruscha sarlavha", max_length=80, blank=True)
    subtitle = models.CharField("Izoh", max_length=120, blank=True, help_text="Katalog uchun bo‘sh qoldirilsa, o‘simliklar soni avtomatik yoziladi.")
    subtitle_ru = models.CharField("Ruscha izoh", max_length=120, blank=True)
    action = models.CharField("Bosilganda", max_length=20, choices=ACTIONS, default="url")
    url = models.URLField("Havola", blank=True, help_text="Faqat “Boshqa havola” tanlanganda kerak.")
    image = models.ImageField("Rasm", upload_to="home/", blank=True, help_text="Bo‘sh qoldirilsa, belgi ko‘rsatiladi.")
    highlight = models.BooleanField("Ajratib ko‘rsatish", default=False)
    position = models.PositiveIntegerField("Tartib", default=0)
    is_active = models.BooleanField("Ko‘rsatish", default=True)

    class Meta:
        ordering = ["position", "id"]
        verbose_name = "Bosh sahifa tugmasi"
        verbose_name_plural = "Bosh sahifa tugmalari"

    def __str__(self):
        return self.title


class Company(models.Model):
    name = models.CharField("Nomi", max_length=150, default="Nodir Archa")
    about = models.TextField("Biz haqimizda", blank=True)
    logo = models.ImageField("Logotip", upload_to="company/", blank=True)
    favicon = models.ImageField("Brauzer belgisi", upload_to="company/", blank=True)
    phone = models.CharField("Telefon", max_length=30)
    second_phone = models.CharField("Ikkinchi telefon", max_length=30, blank=True)
    address = models.CharField("Manzil", max_length=255)
    working_hours = models.CharField("Ish vaqti", max_length=150)
    instagram_url = models.URLField("Instagram", blank=True)
    telegram_url = models.URLField("Telegram", blank=True)
    youtube_url = models.URLField("YouTube", blank=True)
    map_url = models.URLField("Xarita havolasi", blank=True)

    class Meta:
        verbose_name = "Sayt sozlamalari"
        verbose_name_plural = "Sayt sozlamalari"

    def __str__(self):
        return self.name
