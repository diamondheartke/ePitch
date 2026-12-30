from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model

from .models import PlayerProfile


User = get_user_model()


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=False, max_length=254)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={"autocomplete": "username", "placeholder": "Username"})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"autocomplete": "current-password", "placeholder": "Password"})
    )


class PlayerProfileForm(forms.ModelForm):
    class Meta:
        model = PlayerProfile
        fields = (
            "display_name", "bio", "efootball_id", "platform", "country",
            "avatar", "cover_photo", "is_public",
        )
        widgets = {
            "display_name": forms.TextInput(attrs={"maxlength": 40, "placeholder": "How players see you"}),
            "bio": forms.Textarea(attrs={"rows": 4, "maxlength": 240, "placeholder": "Tell the community about your game..."}),
            "efootball_id": forms.TextInput(attrs={"maxlength": 64, "placeholder": "Your in-game eFootball ID"}),
            "country": forms.TextInput(attrs={"maxlength": 56, "placeholder": "Country"}),
        }

    def clean_display_name(self):
        value = self.cleaned_data.get("display_name", "").strip()
        if value and len(value) < 2:
            raise forms.ValidationError("Display names must contain at least 2 characters.")
        return value
