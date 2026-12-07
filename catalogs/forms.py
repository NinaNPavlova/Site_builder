from django import forms
from .models import Catalog, Category


class CatalogForm(forms.ModelForm):
    class Meta:
        model = Catalog
        fields = ["name", "slug", "description", "banner"]
        labels = {
            "name": "Име на каталога",
            "slug": "Адрес на каталога",
            "description": "Описание",
            "banner": "Банер на каталога",
        }
        help_texts = {
            "slug": "Използвай латински букви, цифри и тирета.",
            "banner": "Избери широка снимка за началната част на каталога.",
        }
        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Например: Магазин Рубин"
            }),
            "slug": forms.TextInput(attrs={
                "placeholder": "Например: rubin"
            }),
            "description": forms.Textarea(attrs={
                "placeholder": "Кратко описание на каталога",
                "rows": 4
            }),
            "banner": forms.FileInput(attrs={
                "accept": "image/*"
            }),
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]
        labels = {"name": "Име на категорията"}
        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Например: Детски костюми"
            }),
        }