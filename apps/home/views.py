"""Views for the ePitch home dashboard and lightweight status endpoint."""
from django import get_version
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_GET

from apps.accounts.models import PlayerProfile, PlayerStats


def home_dashboard(request):
    """Render the dashboard using the signed-in player's saved profile."""
    if request.user.is_authenticated:
        try:
            profile = request.user.player_profile
        except PlayerProfile.DoesNotExist:
            profile = None

        try:
            stats = profile.stats if profile else None
        except PlayerStats.DoesNotExist:
            stats = None

        user_profile = {
            "username": profile.display_name if profile else request.user.username,
            "is_guest": False,
            "efootball_id": (profile.efootball_id if profile and profile.efootball_id else "ID pending"),
            "avatar_url": (profile.avatar.url if profile and profile.avatar else
                           "/static/assets/images/logos/epitch-badge-icon.svg"),
            "division": profile.region if profile and profile.region else "Division not set",
            "rating": stats.rating if stats else None,
            "win_rate": f"{stats.win_rate}%" if stats and stats.matches_played else None,
            "gp_currency": stats.gp_balance if stats else None,
            "ep_points": stats.ep_points if stats else None,
            "energy": stats.energy if stats else 100,
            "max_energy": 100,
        }
    else:
        user_profile = {
            "username": "Guest player",
            "is_guest": True,
            "efootball_id": "Sign in to create your player ID",
            "avatar_url": "/static/assets/images/logos/epitch-badge-icon.svg",
            "division": "Guest access",
            "rating": None,
            "win_rate": None,
            "gp_currency": None,
            "ep_points": None,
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
