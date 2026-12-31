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
    username = forms.CharField(
        label="Username",
        max_length=150,
        widget=forms.TextInput(attrs={
            "autocomplete": "username",
            "placeholder": "Your gamer tag",
            "maxlength": 150,
        }),
    )

    class Meta:
        model = PlayerProfile
        fields = (
            "display_name", "bio", "platform", "country",
            "avatar", "cover_photo", "is_public",
        )
        widgets = {
            "display_name": forms.TextInput(attrs={"maxlength": 40, "placeholder": "How players see you"}),
            "bio": forms.Textarea(attrs={"rows": 4, "maxlength": 240, "placeholder": "Tell the community about your game..."}),
            "country": forms.TextInput(attrs={"maxlength": 56, "placeholder": "Country"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.user_id:
            self.fields["username"].initial = self.instance.user.get_username()

    def clean_username(self):
        value = self.cleaned_data.get("username", "").strip()
        if User.objects.filter(username__iexact=value).exclude(pk=self.instance.user_id).exists():
            raise forms.ValidationError("That username is already taken.")
        return value

    def clean_display_name(self):
        value = self.cleaned_data.get("display_name", "").strip()
        if value and len(value) < 2:
            raise forms.ValidationError("Display names must contain at least 2 characters.")
        return value

    def save(self, commit=True):
        profile = super().save(commit=commit)
        if commit:
            user = profile.user
            username = self.cleaned_data["username"]
            if user.get_username() != username:
                user.username = username
                user.save(update_fields=["username"])
        else:
            self._pending_username = self.cleaned_data["username"]
        return profile
