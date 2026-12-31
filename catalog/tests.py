from django.contrib.auth import get_user_model
from unittest.mock import patch
from rest_framework.test import APITestCase

from .models import Category, Company, Product, ProductImage


class CatalogTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(name="Archalar", slug="archalar")
        cls.product = Product.objects.create(category=cls.category, name="Moviy archa", slug="moviy-archa", description="Bog‘ uchun", image="products/archa.jpg", is_featured=True)
        Product.objects.create(category=cls.category, name="Yashirin archa", slug="yashirin", description="", image="products/hidden.jpg", is_active=False)
        ProductImage.objects.create(product=cls.product, image="products/gallery/archa.jpg")

    def test_product_list_and_gallery(self):
        response = self.client.get("/api/products/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)
        product = response.data["results"][0]
        self.assertEqual(product["category"]["slug"], "archalar")
        self.assertEqual(len(product["images"]), 1)
        self.assertTrue(product["image"].startswith("http://testserver/media/"))

    def test_filters_and_search(self):
        for query, count in [("category=archalar", 1), ("category=yoq", 0), ("featured=true", 1), ("search=Moviy", 1), ("search=topilmadi", 0)]:
            with self.subTest(query=query):
                response = self.client.get("/api/products/?" + query)
                self.assertEqual(response.data["count"], count)

    def test_hidden_product_and_category(self):
        self.assertEqual(self.client.get("/api/products/yashirin/").status_code, 404)
        self.category.is_active = False
        self.category.save()
        self.assertEqual(self.client.get("/api/products/moviy-archa/").status_code, 404)
        self.assertEqual(self.client.get("/api/categories/").data["count"], 0)

    def test_api_cannot_change_data_even_as_admin(self):
        user = get_user_model().objects.create_superuser("tester", "test@example.com", "test-password")
        for authenticated in (False, True):
            if authenticated:
                self.client.force_authenticate(user)
            for method, url in [("post", "/api/products/"), ("patch", "/api/products/moviy-archa/"), ("delete", "/api/products/moviy-archa/")]:
                with self.subTest(authenticated=authenticated, method=method):
                    self.assertEqual(getattr(self.client, method)(url, {}, format="json").status_code, 405)
        self.assertTrue(Product.objects.filter(pk=self.product.pk).exists())

    def test_company(self):
        self.assertEqual(self.client.get("/api/company/").status_code, 404)
        Company.objects.create(about="Ko‘chatlar", phone="+998333122020", address="Toshkent", working_hours="08:00–19:00")
        response = self.client.get("/api/company/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["name"], "Nodir Archa")

    def test_assistant_rejects_empty_question_without_calling_ai(self):
        with patch("catalog.views.ask_gemini") as ask:
            response = self.client.post("/api/assistant/", {"question": "   "}, format="json")
        self.assertEqual(response.status_code, 400)
        ask.assert_not_called()

    def test_assistant_only_sends_active_products_to_ai(self):
        with patch("catalog.views.ask_gemini", return_value="Moviy archa mos keladi") as ask:
            response = self.client.post("/api/assistant/", {"question": "Qaysi archa mos?"}, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["answer"], "Moviy archa mos keladi")
        catalog = ask.call_args.args[1]
        self.assertEqual([item["name"] for item in catalog], ["Moviy archa"])
