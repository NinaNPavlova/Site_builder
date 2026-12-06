from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .forms import CatalogForm
from .models import Catalog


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
