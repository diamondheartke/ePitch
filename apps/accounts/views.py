from django.contrib.auth import login, logout
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_http_methods, require_POST

from .forms import PlayerLoginForm, PlayerRegistrationForm
from .models import PlayerProfile, PlayerStats


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect("home:index")

    form = PlayerLoginForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        destination = request.POST.get("next") or request.GET.get("next")
        if destination and url_has_allowed_host_and_scheme(
            destination, allowed_hosts={request.get_host()}, require_https=request.is_secure()
        ):
            return redirect(destination)
        return redirect("home:index")

    return render(request, "accounts/auth.html", {
        "login_form": form,
        "register_form": PlayerRegistrationForm(),
        "active_form": "login",
        "next": request.POST.get("next") or request.GET.get("next", ""),
    })


@require_http_methods(["GET", "POST"])
def register_view(request):
    if request.user.is_authenticated:
        return redirect("home:index")

    form = PlayerRegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        profile = PlayerProfile.objects.create(user=user, display_name=user.username)
        PlayerStats.objects.create(profile=profile)
        login(request, user, backend="apps.accounts.backends.EmailOrUsernameModelBackend")
        return redirect("home:index")

    return render(request, "accounts/auth.html", {
        "login_form": PlayerLoginForm(),
        "register_form": form,
        "active_form": "register",
    })


@require_POST
def logout_view(request):
    logout(request)
    return redirect("accounts:login")
