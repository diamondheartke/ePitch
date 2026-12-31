from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import PlayerProfile


User = get_user_model()


class PlayerProfileTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="first-player", email="first@example.com", password="A-Strong-Test-Pass-42")
        self.profile, _ = PlayerProfile.objects.get_or_create(user=self.user)

    def test_public_id_is_unique_and_stable(self):
        other_user = User.objects.create_user(username="second-player", password="A-Strong-Test-Pass-42")
        other_profile = PlayerProfile.objects.create(user=other_user)
        self.assertNotEqual(self.profile.public_id, other_profile.public_id)
        original_id = self.profile.public_id
        self.profile.display_name = "First Player"
        self.profile.save()
        self.assertEqual(self.profile.public_id, original_id)

    def test_profile_is_available_by_public_uuid(self):
        response = self.client.get(
            reverse("profiles:detail", kwargs={"public_id": self.profile.public_id})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.profile.player_code)
        self.assertNotContains(response, self.user.email)

    def test_private_profile_is_hidden_from_another_user(self):
        self.profile.is_public = False
        self.profile.save()
        other_user = User.objects.create_user(username="visitor", password="A-Strong-Test-Pass-42")
        self.client.force_login(other_user)
        response = self.client.get(
            reverse("profiles:detail", kwargs={"public_id": self.profile.public_id})
        )
        self.assertEqual(response.status_code, 404)

    def test_private_profile_media_is_not_available_to_other_users(self):
        self.profile.is_public = False
        self.profile.save()
        other_user = User.objects.create_user(username="media-visitor", password="A-Strong-Test-Pass-42")
        self.client.force_login(other_user)
        response = self.client.get(
            reverse("profiles:media", kwargs={"public_id": self.profile.public_id, "kind": "avatar"})
        )
        self.assertEqual(response.status_code, 404)

    def test_profile_edit_requires_authentication(self):
        response = self.client.get(reverse("profiles:edit"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_owner_can_update_profile_and_username_without_changing_player_id(self):
        self.client.force_login(self.user)
        original_id = self.profile.public_id
        response = self.client.post(
            reverse("profiles:edit"),
            {
                "username": "new-gamer-tag",
                "display_name": "Diamond",
                "bio": "eFootball player",
                "is_public": "on",
                "public_id": "00000000-0000-0000-0000-000000000000",
                "efootball_id": "USER-SUBMITTED-ID",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.user.refresh_from_db()
        self.profile.refresh_from_db()
        self.assertEqual(self.user.username, "new-gamer-tag")
        self.assertEqual(self.profile.display_name, "Diamond")
        self.assertEqual(self.profile.public_id, original_id)
        self.assertNotEqual(self.profile.player_code, "EP-00000000-0000-0000-0000-000000000000")

    def test_duplicate_username_is_rejected(self):
        User.objects.create_user(username="taken-name", password="A-Strong-Test-Pass-42")
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("profiles:edit"),
            {"username": "taken-name", "display_name": "Diamond"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "That username is already taken.")
