from django.db import models
from catalogs.models import Catalog, Category


class Tag(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Collection(models.Model):
    catalog = models.ForeignKey(Catalog, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    products = models.ManyToManyField(
        "Product",
        blank=True,
        related_name="collections"
    )

    def __str__(self):
        return self.name

class Product(models.Model):
    catalog = models.ForeignKey(
        Catalog,
        on_delete=models.CASCADE
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    tags = models.ManyToManyField(Tag, blank=True)

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="images"
    )
    image = models.ImageField(upload_to="products/")

    def __str__(self):
        return self.product.name

    def clean(self):
        from django.core.exceptions import ValidationError

        if self.product_id:
            images = ProductImage.objects.filter(
                product_id=self.product_id
            )
            if self.pk:
                images = images.exclude(pk=self.pk)

            if images.count() >= 2:
                raise ValidationError(
                    "Могат да бъдат качени до 2 снимки!"
                )


def clean(self):
    from django.core.exceptions import ValidationError

    if self.category_id and self.catalog_id:
        if self.category.catalog_id != self.catalog_id:
            raise ValidationError(
                "Категорията трябва да принадлежи към същия каталог."
            )
