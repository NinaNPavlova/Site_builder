
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.urls import reverse

from catalogs.models import Catalog, Category
from products.models import Product


User = get_user_model()


class CatalogTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="TestPassword123!"
        )

        self.catalog = Catalog.objects.create(
            owner=self.user,
            name="Test Catalog",
            slug="test-catalog",
            description="Test description"
        )

        self.category = Category.objects.create(
            catalog=self.catalog,
            name="Test Category"
        )

        self.product = Product.objects.create(
            catalog=self.catalog,
            category=self.category,
            name="Test Product",
            description="Product description",
            price=25.50
        )

    def test_catalog_string_representation(self):
        self.assertEqual(str(self.catalog), "Test Catalog")

    def test_category_string_representation(self):
        self.assertEqual(str(self.category), "Test Category")

    def test_product_string_representation(self):
        self.assertEqual(str(self.product), "Test Product")

    def test_category_belongs_to_catalog(self):
        self.assertEqual(self.category.catalog, self.catalog)

    def test_product_belongs_to_catalog(self):
        self.assertEqual(self.product.catalog, self.catalog)

    def test_product_belongs_to_category(self):
        self.assertEqual(self.product.category, self.category)

    def test_product_price_is_saved(self):
        self.assertEqual(self.product.price, 25.50)

    def test_product_can_have_no_price(self):
        product = Product.objects.create(
            catalog=self.catalog,
            category=self.category,
            name="Free Product"
        )
        self.assertIsNone(product.price)

    def test_product_valid_category(self):
        self.product.full_clean()

    def test_public_catalog_returns_200(self):
        response = self.client.get(
            reverse("public_catalog", kwargs={"slug": self.catalog.slug})
        )
        self.assertEqual(response.status_code, 200)

    def test_public_catalog_displays_name(self):
        response = self.client.get(
            reverse("public_catalog", kwargs={"slug": self.catalog.slug})
        )
        self.assertContains(response, "Test Catalog")

    def test_public_category_returns_200(self):
        response = self.client.get(
            reverse(
                "public_category",
                kwargs={
                    "slug": self.catalog.slug,
                    "pk": self.category.pk
                }
            )
        )
        self.assertEqual(response.status_code, 200)

    def test_public_category_displays_product(self):
        response = self.client.get(
            reverse(
                "public_category",
                kwargs={
                    "slug": self.catalog.slug,
                    "pk": self.category.pk
                }
            )
        )
        self.assertContains(response, "Test Product")

    def test_public_product_returns_200(self):
        response = self.client.get(
            reverse(
                "public_product",
                kwargs={
                    "slug": self.catalog.slug,
                    "pk": self.product.pk
                }
            )
        )
        self.assertEqual(response.status_code, 200)

    def test_public_product_displays_description(self):
        response = self.client.get(
            reverse(
                "public_product",
                kwargs={
                    "slug": self.catalog.slug,
                    "pk": self.product.pk
                }
            )
        )
        self.assertContains(response, "Product description")

    def test_category_from_another_catalog_returns_404(self):
        other_user = User.objects.create_user(
            username="otheruser",
            email="other@example.com",
            password="TestPassword123!"
        )
        other_catalog = Catalog.objects.create(
            owner=other_user,
            name="Other Catalog",
            slug="other-catalog"
        )
        other_category = Category.objects.create(
            catalog=other_catalog,
            name="Other Category"
        )

        response = self.client.get(
            reverse(
                "public_category",
                kwargs={
                    "slug": self.catalog.slug,
                    "pk": other_category.pk
                }
            )
        )
        self.assertEqual(response.status_code, 404)

    def test_product_from_another_catalog_returns_404(self):
        other_user = User.objects.create_user(
            username="thirduser",
            email="third@example.com",
            password="TestPassword123!"
        )
        other_catalog = Catalog.objects.create(
            owner=other_user,
            name="Other Catalog",
            slug="third-catalog"
        )
        other_category = Category.objects.create(
            catalog=other_catalog,
            name="Other Category"
        )
        other_product = Product.objects.create(
            catalog=other_catalog,
            category=other_category,
            name="Other Product"
        )

        response = self.client.get(
            reverse(
                "public_product",
                kwargs={
                    "slug": self.catalog.slug,
                    "pk": other_product.pk
                }
            )
        )
        self.assertEqual(response.status_code, 404)

    def test_catalog_creation_requires_login(self):
        response = self.client.get(reverse("catalogs:create"))
        self.assertEqual(response.status_code, 302)

    def test_logged_in_user_can_open_catalog_creation(self):
        new_user = User.objects.create_user(
            username="emptyuser",
            email="empty@example.com",
            password="TestPassword123!"
        )

        self.client.login(
            username="emptyuser",
            password="TestPassword123!"
        )

        response = self.client.get(reverse("catalogs:create"))
        self.assertEqual(response.status_code, 200)

    def test_logged_in_user_can_create_catalog(self):
        new_user = User.objects.create_user(
            username="newuser",
            email="new@example.com",
            password="TestPassword123!"
        )
        self.client.login(
            username="newuser",
            password="TestPassword123!"
        )

        response = self.client.post(
            reverse("catalogs:create"),
            {
                "name": "New Catalog",
                "slug": "new-catalog",
                "description": "My new catalog"
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Catalog.objects.filter(owner=new_user).exists()
        )
