from django.conf import settings
from django.db import models


class PlayerProfile(models.Model):
    """Public-facing ePitch identity attached to a Django account."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="player_profile",
    )
    efootball_id = models.CharField(max_length=32, unique=True, null=True, blank=True)
    display_name = models.CharField(max_length=40)
    avatar = models.ImageField(upload_to="avatars/", blank=True)
    region = models.CharField(max_length=80, blank=True)
    bio = models.CharField(max_length=240, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.display_name or self.user.username


class PlayerStats(models.Model):
    """Competitive values kept separate from login and identity information."""

    profile = models.OneToOneField(
        PlayerProfile,
        on_delete=models.CASCADE,
        related_name="stats",
    )
    rating = models.PositiveIntegerField(default=1000)
    wins = models.PositiveIntegerField(default=0)
    losses = models.PositiveIntegerField(default=0)
    draws = models.PositiveIntegerField(default=0)
    gp_balance = models.PositiveBigIntegerField(default=0)
    ep_points = models.PositiveIntegerField(default=0)
    energy = models.PositiveSmallIntegerField(default=100)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def matches_played(self):
        return self.wins + self.losses + self.draws

    @property
    def win_rate(self):
        played = self.matches_played
        return round((self.wins / played) * 100, 1) if played else 0

    def __str__(self):
        return f"{self.profile.display_name} stats"
