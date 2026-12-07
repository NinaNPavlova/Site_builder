from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .forms import RegisterForm
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.views.decorators.http import require_POST

class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("login")

@require_POST
def custom_logout(request):
    logout(request)
    return redirect("home")

