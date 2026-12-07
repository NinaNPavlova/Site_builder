from django.urls import path

from .views import (
    ProductListView,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
    ProductImageCreateView,
    ProductAPIView,
)

app_name = "products"

urlpatterns = [
    path("", ProductListView.as_view(), name="product_list"),
    path("create/", ProductCreateView.as_view(), name="product_create"),
    path("<int:pk>/edit/", ProductUpdateView.as_view(), name="product_update"),
    path("<int:pk>/delete/", ProductDeleteView.as_view(), name="product_delete"),
    path("<int:product_id>/images/add/", ProductImageCreateView.as_view(), name="image_add"),
    path("api/<slug:slug>/", ProductAPIView.as_view(), name="product_api"),
]