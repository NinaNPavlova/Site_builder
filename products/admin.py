from django.contrib import admin
from .models import Tag, Collection, Product, ProductImage


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "catalog", "category", "price")
    list_filter = ("catalog", "category")
    search_fields = ("name",)
    inlines = [ProductImageInline]


admin.site.register(Tag)
admin.site.register(Collection)