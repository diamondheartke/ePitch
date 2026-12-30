from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.http import FileResponse, Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from PIL import Image

from .forms import LoginForm, PlayerProfileForm, RegisterForm
from .models import PlayerProfile


def header_profile(user):
    if not user.is_authenticated:
        return {
            "username": "Guest",
            "avatar_url": "/static/assets/images/logos/epitch-badge-icon.svg",
            "is_guest": True,
        }
    profile, _ = PlayerProfile.objects.get_or_create(user=user)
    return {
        "username": profile.public_name,
        "avatar_url": reverse("profiles:media", kwargs={"public_id": profile.public_id, "kind": "avatar"}) if profile.avatar else "/static/assets/images/logos/epitch-badge-icon.svg",
        "is_guest": False,
        "player_code": profile.player_code,
        "profile_url": reverse("profiles:detail", kwargs={"public_id": profile.public_id}),
    }


class ProfileLoginView(LoginView):
    template_name = "profiles/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True


class ProfileLogoutView(LogoutView):
    next_page = "home:index"


def register(request):
    if request.user.is_authenticated:
        return redirect("home:index")
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            PlayerProfile.objects.get_or_create(user=user)
            login(request, user)
            messages.success(request, "Your ePitch account is ready. Complete your player profile.")
            return redirect("profiles:edit")
    else:
        form = RegisterForm()
    return render(request, "profiles/register.html", {"form": form})


def profile_media(request, public_id, kind):
    """Serve profile images only when the profile is public or viewed by its owner."""
    profile = get_object_or_404(PlayerProfile, public_id=public_id)
    if not profile.is_public and (
        not request.user.is_authenticated or request.user.pk != profile.user_id
    ):
        raise Http404

    image_field = profile.avatar if kind == "avatar" else profile.cover_photo if kind == "cover" else None
    if image_field is None or not image_field:
        raise Http404

    try:
        with image_field.open("rb") as probe:
            with Image.open(probe) as image:
                image_format = image.format
        stream = image_field.open("rb")
    except (OSError, ValueError):
        raise Http404

    content_type = Image.MIME.get(image_format, "application/octet-stream")
    cache_control = "public, max-age=3600" if profile.is_public else "private, no-store"
    return FileResponse(
        stream,
        content_type=content_type,
        headers={
            "X-Content-Type-Options": "nosniff",
            "Cache-Control": cache_control,
        },
    )


def profile_detail(request, public_id):
    profile = get_object_or_404(PlayerProfile, public_id=public_id)
    if not profile.is_public and (
        not request.user.is_authenticated or request.user.pk != profile.user_id
    ):
        raise Http404
    return render(request, "profiles/detail.html", {
        "profile": profile,
        "user_profile": header_profile(request.user),
        "is_owner": request.user.is_authenticated and request.user.pk == profile.user_id,
    })


@login_required
def profile_edit(request):
    profile, _ = PlayerProfile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = PlayerProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your player profile has been updated.")
            return redirect("profiles:detail", public_id=profile.public_id)
    else:
        form = PlayerProfileForm(instance=profile)
    return render(request, "profiles/edit.html", {
        "form": form,
        "profile": profile,
        "user_profile": header_profile(request.user),
    })
