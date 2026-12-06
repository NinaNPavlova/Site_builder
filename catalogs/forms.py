from django import forms
from .models import Catalog


class CatalogForm(forms.ModelForm):
    class Meta:
        model = Catalog
        fields = ["name", "slug", "description"]
        labels = {
            "name": "Име на каталога",
            "slug": "Адрес на каталога",
            "description": "Описание",
        }
        help_texts = {
            "slug": "Използвай латински букви, цифри и тирета.",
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
                "rows": 4,
            }),
        }