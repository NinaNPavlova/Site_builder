from django.db import models
from django.conf import settings



class Catalog(models.Model):
    owner = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    banner = models.ImageField(
        upload_to="catalog_banners/",
        blank=True,
        null=True
    )


class Category(models.Model):
    catalog = models.ForeignKey(
        Catalog,
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
