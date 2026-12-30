# Generated for the initial ePitch player profile schema.
import django.conf
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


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
                ("efootball_id", models.CharField(blank=True, max_length=32, null=True, unique=True)),
                ("display_name", models.CharField(max_length=40)),
                ("avatar", models.ImageField(blank=True, upload_to="avatars/")),
                ("region", models.CharField(blank=True, max_length=80)),
                ("bio", models.CharField(blank=True, max_length=240)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("user", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="player_profile", to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name="PlayerStats",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("rating", models.PositiveIntegerField(default=1000)),
                ("wins", models.PositiveIntegerField(default=0)),
                ("losses", models.PositiveIntegerField(default=0)),
                ("draws", models.PositiveIntegerField(default=0)),
                ("gp_balance", models.PositiveBigIntegerField(default=0)),
                ("ep_points", models.PositiveIntegerField(default=0)),
                ("energy", models.PositiveSmallIntegerField(default=100)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("profile", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="stats", to="accounts.playerprofile")),
            ],
        ),
    ]
