
from django import forms
from django.core.exceptions import ValidationError
from .models import Product, ProductImage


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput)
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        if not data:
            return []

        if isinstance(data, (list, tuple)):
            return [
                super(MultipleFileField, self).clean(file, initial)
                for file in data
            ]

        return [super().clean(data, initial)]


class ProductForm(forms.ModelForm):
    images = MultipleFileField(
        required=False,
        label="Снимки на продукта (до 2)",
        widget=MultipleFileInput(attrs={"accept": "image/*"})
    )

    class Meta:
        model = Product
        fields = ["category", "name", "description", "price"]
        labels = {
            "category": "Категория",
            "name": "Име на продукта",
            "description": "Описание",
            "price": "Цена (€)",
        }
        widgets = {
            "category": forms.Select(),
            "name": forms.TextInput(attrs={
                "placeholder": "Например: Детски костюм"
            }),
            "description": forms.Textarea(attrs={
                "placeholder": "Добави кратко описание на продукта...",
                "rows": 5
            }),
            "price": forms.NumberInput(attrs={
                "placeholder": "Например: 25.00",
                "step": "0.01",
                "min": "0"
            }),
        }

    def __init__(self, *args, catalog=None, **kwargs):
        super().__init__(*args, **kwargs)

        if catalog:
            self.fields["category"].queryset = catalog.category_set.all()

    def clean_images(self):
        images = self.cleaned_data.get("images", [])

        existing_count = (
            self.instance.images.count()
            if self.instance and self.instance.pk
            else 0
        )

        if existing_count + len(images) > 2:
            raise ValidationError(
                "Можеш да добавиш максимум 2 снимки към един продукт."
            )

        return images


class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage
        fields = ["image"]
        labels = {"image": "Снимка на продукта"}
