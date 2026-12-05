from django.contrib import admin
from .models import Product, ProductImage, Tag, Collection

admin.site.register(Collection)
admin.site.register(Product)
admin.site.register(ProductImage)
admin.site.register(Tag)

