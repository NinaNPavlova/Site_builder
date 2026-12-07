from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, DetailView

from .forms import CatalogForm, CategoryForm
from .models import Catalog, Category
from products.models import Product


class CatalogCreateView(LoginRequiredMixin, CreateView):
    model = Catalog
    form_class = CatalogForm
    template_name = "catalogs/catalog_form.html"
    success_url = reverse_lazy("dashboard:home")

    def dispatch(self, request, *args, **kwargs):
        if hasattr(request.user, "catalog"):
            return redirect("dashboard:home")
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class CategoryListView(LoginRequiredMixin, ListView):
    model = Category
    template_name = "catalogs/category_list.html"
    context_object_name = "categories"

    def get_queryset(self):
        return Category.objects.filter(
            catalog=self.request.user.catalog
        )


class CategoryCreateView(LoginRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = "catalogs/category_form.html"
    success_url = reverse_lazy("catalogs:category_list")

    def form_valid(self, form):
        form.instance.catalog = self.request.user.catalog
        return super().form_valid(form)


class PublicCatalogView(DetailView):
    model = Catalog
    template_name = "catalogs/public_catalog.html"
    context_object_name = "catalog"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return Catalog.objects.prefetch_related(
            "category_set__product_set__images"
        )


class PublicCategoryDetailView(DetailView):
    model = Category
    template_name = "catalogs/public_category.html"
    context_object_name = "category"

    def get_queryset(self):
        return Category.objects.filter(
            catalog__slug=self.kwargs["slug"]
        ).prefetch_related("product_set__images")


class PublicProductDetailView(DetailView):
    model = Product
    template_name = "catalogs/public_product.html"
    context_object_name = "product"

    def get_queryset(self):
        return Product.objects.filter(
            catalog__slug=self.kwargs["slug"]
        ).prefetch_related("images")


class CategoryCreateView(LoginRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = "catalogs/category_form.html"
    success_url = reverse_lazy("catalogs:category_list")

    def form_valid(self, form):
        form.instance.catalog = self.request.user.catalog
        return super().form_valid(form)

class PublicCatalogView(DetailView):
    model = Catalog
    template_name = "catalogs/public_catalog.html"
    context_object_name = "catalog"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return Catalog.objects.prefetch_related(
            "category_set__product_set__images"
        )