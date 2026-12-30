"""Views for the ePitch home dashboard and lightweight status endpoint."""
from django import get_version
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_GET


def home_dashboard(request):
    """Render the public dashboard with a safe guest profile by default."""
    is_authenticated = request.user.is_authenticated
    if is_authenticated:
        user_profile = {
            "username": request.user.username,
            "is_guest": False,
            "efootball_id": getattr(request.user, "efootball_id", "EP-PLAYER"),
            "avatar_url": "/static/assets/images/logos/epitch-badge-icon.svg",
            "division": getattr(request.user, "division", "Division not set"),
            "rating": getattr(request.user, "rating", None),
            "win_rate": getattr(request.user, "win_rate", None),
            "gp_currency": getattr(request.user, "gp_currency", None),
            "ep_points": getattr(request.user, "ep_points", None),
            "energy": getattr(request.user, "energy", 100),
            "max_energy": getattr(request.user, "max_energy", 100),
        }
    else:
        user_profile = {
            "username": "Guest Tactical Manager",
            "is_guest": True,
            "efootball_id": "EP-GUEST-001",
            "avatar_url": "/static/assets/images/logos/epitch-badge-icon.svg",
            "division": "Trial Division",
            "rating": 1200,
            "win_rate": "50%",
            "gp_currency": 50000,
            "ep_points": 250,
            "energy": 100,
            "max_energy": 100,
        }

    featured_modes = [
        {
            "id": "mode-matchday", "title": "MATCHDAY CLASH",
            "badge": "LIVE EVENT", "badge_color": "#ff0055",
            "description": "Competitive matchmaking and weekend double Elo rewards.",
            "accent": "#00ff87", "cta": "ENTER ARENA",
            "active_players": "12,480 Online",
        },
        {
            "id": "mode-squad", "title": "TACTICAL SQUAD LAB",
            "badge": "META 4-2-1-3", "badge_color": "#00e5ff",
            "description": "Explore formations, player chemistry and custom tactics.",
            "accent": "#00e5ff", "cta": "EDIT FORMATION",
            "team_strength": "3,140 OVR",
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
            "viewers": "342 Watching",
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
