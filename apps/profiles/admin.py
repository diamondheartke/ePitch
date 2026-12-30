from django.contrib import admin

from .models import PlayerProfile


@admin.register(PlayerProfile)
class PlayerProfileAdmin(admin.ModelAdmin):
    list_display = ("player_code", "display_name", "user", "platform", "country", "is_public")
    search_fields = ("display_name", "user__username", "user__email", "efootball_id", "public_id")
    list_filter = ("platform", "country", "is_public")
    readonly_fields = ("public_id", "created_at", "updated_at")
