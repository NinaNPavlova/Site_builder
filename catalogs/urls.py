from django.urls import path
from .views import CatalogCreateView

app_name = "catalogs"

urlpatterns = [
    path("create/", CatalogCreateView.as_view(), name="create"),
]