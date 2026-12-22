from django.contrib.auth import get_user_model
from django.db import models

from core.constants import PROJECT_NAME_MAX_LENGTH, PROJECT_STATUS_MAX_LENGTH
from core.validators import validate_github_url

User = get_user_model()


class Project(models.Model):
    name = models.CharField("Название", max_length=PROJECT_NAME_MAX_LENGTH)
    description = models.TextField("Описание", blank=True)
    owner = models.ForeignKey(
        User,
        verbose_name="Владелец",
        related_name="owned_projects",
        on_delete=models.CASCADE,
    )
    created_at = models.DateTimeField("Создан", auto_now_add=True)
    github_url = models.URLField(
        "Ссылка проекта на GitHub", blank=True, validators=[validate_github_url]
    )

    class Status(models.TextChoices):
        OPEN = "open", "Open"
        CLOSED = "closed", "Closed"

    status = models.CharField(
        "Статус", max_length=PROJECT_STATUS_MAX_LENGTH, choices=Status.choices
    )
    participants = models.ManyToManyField(
        User, verbose_name="Участники", blank=True, related_name="participated_projects"
    )

    class Meta:
        ordering = ("-created_at",)
        verbose_name = "Проект"
        verbose_name_plural = "проекты"

    def __str__(self):
        return self.name
