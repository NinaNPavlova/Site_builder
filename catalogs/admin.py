from django.contrib import admin
from .models import Catalog, Category


@admin.register(Catalog)
class CatalogAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "slug")
    search_fields = ("name", "slug", "owner__username")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "catalog")
    list_filter = ("catalog",)
    search_fields = ("name",)