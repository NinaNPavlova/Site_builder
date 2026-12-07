
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.shortcuts import redirect
from django.http import Http404

from .models import Product, ProductImage
from .forms import ProductForm, ProductImageForm

from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny
from .serializers import ProductSerializer


class ProductListView(LoginRequiredMixin, ListView):
    model = Product
    template_name = "products/product_list.html"
    context_object_name = "products"

    def get_queryset(self):
        return Product.objects.filter(
            catalog=self.request.user.catalog
        ).prefetch_related("images")


class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = "products/product_form.html"
    success_url = reverse_lazy("products:product_list")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["catalog"] = self.request.user.catalog
        return kwargs

    def form_valid(self, form):
        self.object = form.save(commit=False)
        self.object.catalog = self.request.user.catalog
        self.object.save()
        form.save_m2m()

        for image in form.cleaned_data["images"]:
            ProductImage.objects.create(
                product=self.object,
                image=image
            )

        return redirect(self.get_success_url())


class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = "products/product_form.html"
    success_url = reverse_lazy("products:product_list")

    def get_queryset(self):
        return Product.objects.filter(
            catalog=self.request.user.catalog
        )

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["catalog"] = self.request.user.catalog
        return kwargs

    def form_valid(self, form):
        self.object = form.save()

        for image in form.cleaned_data["images"]:
            ProductImage.objects.create(
                product=self.object,
                image=image
            )

        return redirect(self.get_success_url())


class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = "products/product_confirm_delete.html"
    success_url = reverse_lazy("products:product_list")

    def get_queryset(self):
        return Product.objects.filter(
            catalog=self.request.user.catalog
        )


class ProductImageCreateView(LoginRequiredMixin, CreateView):
    model = ProductImage
    form_class = ProductImageForm
    template_name = "products/image_form.html"

    def dispatch(self, request, *args, **kwargs):
        self.product = Product.objects.filter(
            pk=kwargs["product_id"],
            catalog=request.user.catalog
        ).first()

        if not self.product:
            raise Http404

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.product = self.product
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("products:product_list")


class ProductAPIView(ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Product.objects.filter(
            catalog__slug=self.kwargs["slug"]
        )
