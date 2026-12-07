from django.urls import path
from .views import CatalogCreateView, CategoryListView, CategoryCreateView

app_name = "catalogs"

urlpatterns = [
    path("create/", CatalogCreateView.as_view(), name="create"),
    path("categories/", CategoryListView.as_view(), name="category_list"),
    path("categories/create/", CategoryCreateView.as_view(), name="category_create"),
]