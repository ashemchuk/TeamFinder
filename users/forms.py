from django import forms
from django.contrib.auth.password_validation import validate_password

from .models import User
from .validators import phone_validator


class RegistrationForm(forms.ModelForm):
    password = forms.CharField(
        label='Пароль', strip=False, widget=forms.PasswordInput,
    )

    class Meta:
        model = User
        fields = ('name', 'surname', 'email', 'password')

    def clean_email(self):
        return User.objects.normalize_email(self.cleaned_data['email'])

    def clean_password(self):
        password = self.cleaned_data['password']
        validate_password(password, User(**self.cleaned_data))
        return password

    def save(self, commit=True):
        self.instance.set_password(self.cleaned_data['password'])
        return super().save(commit=commit)


class LoginForm(forms.Form):
    email = forms.EmailField(label='Почтовый адрес')
    password = forms.CharField(
        label='Пароль', strip=False, widget=forms.PasswordInput,
    )

    def clean_email(self):
        return User.objects.normalize_email(self.cleaned_data['email'])


class ProfileForm(forms.ModelForm):
    phone = forms.CharField(
        label='Номер телефона', max_length=12, validators=[phone_validator],
    )

    class Meta:
        model = User
        fields = ('name', 'surname', 'avatar', 'about', 'phone', 'github_url')
        widgets = {'avatar': forms.FileInput()}

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        return '+7' + phone[1:] if phone.startswith('8') else phone
