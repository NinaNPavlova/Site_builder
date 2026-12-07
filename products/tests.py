
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from catalogs.models import Catalog, Category
from products.models import Product


User = get_user_model()


class ProductTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="productuser",
            email="product@example.com",
            password="TestPassword123!"
        )

        self.catalog = Catalog.objects.create(
            owner=self.user,
            name="Product Catalog",
            slug="product-catalog"
        )

        self.category = Category.objects.create(
            catalog=self.catalog,
            name="Accessories"
        )

        self.product = Product.objects.create(
            catalog=self.catalog,
            category=self.category,
            name="Test Item",
            description="Beautiful item",
            price=19.99
        )

    def test_product_image_relation_exists(self):
        self.assertTrue(hasattr(self.product, "images"))

    def test_product_tags_relation_exists(self):
        self.assertTrue(hasattr(self.product, "tags"))

    def test_product_can_be_updated(self):
        self.product.name = "Updated Item"
        self.product.save()
        self.product.refresh_from_db()
        self.assertEqual(self.product.name, "Updated Item")

    def test_product_can_be_deleted(self):
        product_id = self.product.pk
        self.product.delete()
        self.assertFalse(Product.objects.filter(pk=product_id).exists())

    def test_product_description_is_optional(self):
        product = Product.objects.create(
            catalog=self.catalog,
            category=self.category,
            name="No Description"
        )
        self.assertEqual(product.description, "")

    def test_product_list_requires_login(self):
        response = self.client.get(reverse("products:product_list"))
        self.assertEqual(response.status_code, 302)

    def test_logged_in_user_can_open_product_list(self):
        self.client.login(
            username="productuser",
            password="TestPassword123!"
        )
        response = self.client.get(reverse("products:product_list"))
        self.assertEqual(response.status_code, 200)
