from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from django.db.models.functions import Lower

from core.constants import (
    ABOUT_MAX_LENGTH,
    PHONE_MAX_LENGTH,
    SKILL_NAME_MAX_LENGTH,
    USER_NAME_MAX_LENGTH,
)
from core.validators import validate_github_url

from .avatars import generate_avatar
from .managers import UserManager
from .validators import phone_validator


class Skill(models.Model):
    name = models.CharField("Навык", max_length=SKILL_NAME_MAX_LENGTH)

    class Meta:
        verbose_name = "Навык"
        verbose_name_plural = "навыки"
        constraints = [
            models.UniqueConstraint(
                Lower("name"),
                name="unique_skill_name_lower",
                violation_error_message="Такой навык уже существует.",
            ),
        ]

    def __str__(self):
        return self.name


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField("Почтовый адрес", unique=True)
    name = models.CharField("Имя", max_length=USER_NAME_MAX_LENGTH)
    surname = models.CharField("Фамилия", max_length=USER_NAME_MAX_LENGTH)
    avatar = models.ImageField("Аватар", upload_to="avatars/")
    phone = models.CharField(
        "Номер телефона",
        max_length=PHONE_MAX_LENGTH,
        blank=True,
        null=True,
        unique=True,
        validators=[phone_validator],
    )
    github_url = models.URLField(
        "Аккаунт на GitHub", blank=True, validators=[validate_github_url]
    )
    about = models.TextField("О себе", max_length=ABOUT_MAX_LENGTH, blank=True)
    is_active = models.BooleanField("Активен", default=True)
    is_staff = models.BooleanField("Доступ к админке", default=False)
    skills = models.ManyToManyField(
        Skill,
        verbose_name="Навыки",
        blank=True,
        related_name="users",
    )

    USERNAME_FIELD = "email"

    REQUIRED_FIELDS = ["name", "surname"]

    objects = UserManager()

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "пользователи"

    def __str__(self):
        return f"{self.name} {self.surname}"

    def clean(self):
        super().clean()
        self.email = User.objects.normalize_email(self.email)
        if self.phone and self.phone.startswith("8"):
            self.phone = "+7" + self.phone[1:]

    def save(self, *args, **kwargs):
        if self.pk is None and not self.avatar:
            self.avatar = generate_avatar(self.name)

        super().save(*args, **kwargs)
