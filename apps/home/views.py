"""Views for the ePitch home dashboard and lightweight status endpoint."""
from django import get_version
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_GET

from apps.profiles.models import PlayerProfile


def home_dashboard(request):
    """Render the dashboard with real identity data and honest guest defaults."""
    if request.user.is_authenticated:
        profile, _ = PlayerProfile.objects.get_or_create(user=request.user)
        user_profile = {
            "username": profile.public_name,
            "is_guest": False,
            "player_code": profile.player_code,
            "profile_url": reverse("profiles:detail", kwargs={"public_id": profile.public_id}),
            "avatar_url": reverse("profiles:media", kwargs={"public_id": profile.public_id, "kind": "avatar"}) if profile.avatar else "/static/assets/images/logos/epitch-badge-icon.svg",
            "efootball_id": profile.efootball_id or profile.player_code,
            "division": "Player profile",
            "platform": profile.get_platform_display() if profile.platform else "Not set",
            "rating": None,
            "win_rate": None,
            "gp_currency": None,
            "ep_points": None,
            "energy": None,
            "max_energy": None,
        }
    else:
        user_profile = {
            "username": "Guest",
            "is_guest": True,
            "player_code": "GUEST",
            "avatar_url": "/static/assets/images/logos/epitch-badge-icon.svg",
            "efootball_id": "Sign in to create your player ID",
            "division": "Guest",
            "platform": "Not set",
            "rating": None,
            "win_rate": None,
            "gp_currency": None,
            "ep_points": None,
            "energy": None,
            "max_energy": None,
        }

    featured_modes = [
        {
            "id": "mode-matchday", "title": "MATCHDAY CLASH",
            "badge": "LIVE EVENT", "badge_color": "#ff0055",
            "description": "Competitive matchmaking and weekend double Elo rewards.",
            "accent": "#00ff87", "cta": "ENTER ARENA",
            "active_players": "Community mode",
        },
        {
            "id": "mode-squad", "title": "TACTICAL SQUAD LAB",
            "badge": "META 4-2-1-3", "badge_color": "#00e5ff",
            "description": "Explore formations, player chemistry and custom tactics.",
            "accent": "#00e5ff", "cta": "EDIT FORMATION",
            "team_strength": "Planning",
        },
        {
            "id": "mode-tournaments", "title": "MASTERS CUP",
            "badge": "TOURNAMENTS", "badge_color": "#f59e0b",
            "description": "Follow community competitions and knockout brackets.",
            "accent": "#f59e0b", "cta": "VIEW BRACKETS",
            "status": "Coming soon",
        },
        {
            "id": "mode-spectator", "title": "SPECTATOR ARENA",
            "badge": "LIVE", "badge_color": "#ff0055",
            "description": "Follow live match broadcasts and community events.",
            "accent": "#00ff87", "cta": "SPECTATE NOW",
            "viewers": "Coming soon",
        },
    ]
    return render(request, "home/index.html", {
        "page_title": "ePitch — The eFootball Community",
        "user_profile": user_profile,
        "featured_modes": featured_modes,
        "active_tab": "home",
    })


@require_GET
def home_state_api(request):
    """Return basic values read from the running Django process."""
    return JsonResponse({
        "status": "ok",
        "server": "Django " + get_version(),
        "system_ready": True,
        "database": connection.vendor,
        "active_match_rooms": None,
        "server_time": timezone.now().isoformat(),
    })
