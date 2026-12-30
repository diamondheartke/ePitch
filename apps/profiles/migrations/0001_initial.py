import uuid

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import apps.profiles.models
import apps.profiles.validators


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="PlayerProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("public_id", models.UUIDField(default=uuid.uuid4, editable=False, unique=True)),
                ("display_name", models.CharField(blank=True, max_length=40)),
                ("bio", models.CharField(blank=True, max_length=240)),
                ("efootball_id", models.CharField(blank=True, max_length=64)),
                ("platform", models.CharField(blank=True, choices=[("android", "Android"), ("ios", "iOS"), ("playstation", "PlayStation"), ("xbox", "Xbox"), ("pc", "PC"), ("other", "Other")], max_length=16)),
                ("country", models.CharField(blank=True, max_length=56)),
                ("avatar", models.ImageField(blank=True, upload_to=apps.profiles.models.avatar_upload_path, validators=[apps.profiles.validators.validate_profile_image])),
                ("cover_photo", models.ImageField(blank=True, upload_to=apps.profiles.models.cover_upload_path, validators=[apps.profiles.validators.validate_profile_image])),
                ("is_public", models.BooleanField(default=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("user", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="player_profile", to=settings.AUTH_USER_MODEL)),
            ],
            options={"ordering": ("-created_at",)},
        ),
    ]
