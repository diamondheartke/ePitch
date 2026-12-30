from django.contrib import admin

from .models import PlayerProfile, PlayerStats


class PlayerStatsInline(admin.StackedInline):
    model = PlayerStats
    can_delete = False
    extra = 0


@admin.register(PlayerProfile)
class PlayerProfileAdmin(admin.ModelAdmin):
    list_display = ("display_name", "user", "efootball_id", "region", "created_at")
    search_fields = ("display_name", "user__username", "user__email", "efootball_id")
    inlines = (PlayerStatsInline,)
