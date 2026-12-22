from django import forms
from django.contrib.auth.password_validation import validate_password

from core.constants import PHONE_MAX_LENGTH

from .models import User
from .validators import phone_validator


class RegistrationForm(forms.ModelForm):
    password = forms.CharField(
        label="Пароль",
        strip=False,
        widget=forms.PasswordInput,
    )

    class Meta:
        model = User
        fields = ("name", "surname", "email", "password")

    def clean_password(self):
        password = self.cleaned_data["password"]
        validate_password(password, User(**self.cleaned_data))
        return password

    def save(self, commit=True):
        self.instance.set_password(self.cleaned_data["password"])
        return super().save(commit=commit)


class LoginForm(forms.Form):
    email = forms.EmailField(label="Почтовый адрес")
    password = forms.CharField(
        label="Пароль",
        strip=False,
        widget=forms.PasswordInput,
    )

    def clean_email(self):
        return User.objects.normalize_email(self.cleaned_data["email"])


class ProfileForm(forms.ModelForm):
    phone = forms.CharField(
        label="Номер телефона",
        max_length=PHONE_MAX_LENGTH,
        validators=[phone_validator],
    )

    class Meta:
        model = User
        fields = ("name", "surname", "avatar", "about", "phone", "github_url")
        widgets = {"avatar": forms.FileInput()}
