import uuid

from django.conf import settings
from django.db import models

from .validators import validate_profile_image


def avatar_upload_path(instance, filename):
    return "profiles/{}/avatar/{}".format(instance.user_id, filename)


def cover_upload_path(instance, filename):
    return "profiles/{}/cover/{}".format(instance.user_id, filename)


class PlayerProfile(models.Model):
    PLATFORM_CHOICES = (
        ("android", "Android"),
        ("ios", "iOS"),
        ("playstation", "PlayStation"),
        ("xbox", "Xbox"),
        ("pc", "PC"),
        ("other", "Other"),
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="player_profile",
    )
    public_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    display_name = models.CharField(max_length=40, blank=True)
    bio = models.CharField(max_length=240, blank=True)
    efootball_id = models.CharField(max_length=64, blank=True)
    platform = models.CharField(max_length=16, choices=PLATFORM_CHOICES, blank=True)
    country = models.CharField(max_length=56, blank=True)
    avatar = models.ImageField(
        upload_to=avatar_upload_path,
        blank=True,
        validators=[validate_profile_image],
    )
    cover_photo = models.ImageField(
        upload_to=cover_upload_path,
        blank=True,
        validators=[validate_profile_image],
    )
    is_public = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self):
        return "{} ({})".format(self.public_name, self.player_code)

    @property
    def public_name(self):
        name = (self.display_name or "").strip()
        if name:
            return name
        username = (self.user.get_username() or "").strip()
        if username:
            return username
        return "Player-{}".format(self.public_id.hex[:8].upper())

    @property
    def player_code(self):
        return "EP-{}".format(self.public_id.hex[:12].upper())
