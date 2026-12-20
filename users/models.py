from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models

from .managers import UserManager


class Skill(models.Model):
    name = models.CharField('Навык', max_length=124, unique=True)

    class Meta:
        verbose_name = 'Навык'
        verbose_name_plural = 'навыки'

    def __str__(self):
        return self.name


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField('Почтовый адрес', unique=True)
    name = models.CharField('Имя', max_length=124)
    surname = models.CharField('Фамилия', max_length=124)
    # TODO: generate with firts letter of name
    avatar = models.ImageField('Аватар', upload_to='avatars/')
    # TODO: validate
    phone = models.CharField(
        'Номер телефона',
        max_length=12,
        blank=True,
        null=True)
    # TODO: validate
    github_url = models.URLField('Аккаунт на GitHub', blank=True)
    about = models.TextField('О себе', max_length=256, blank=True)
    is_active = models.BooleanField('Активен', default=True)
    is_staff = models.BooleanField('Доступ к админке', default=False)
    skills = models.ManyToManyField(
        Skill,
        verbose_name='Навыки',
        blank=True,
        related_name='users',
    )

    USERNAME_FIELD = 'email'

    REQUIRED_FIELDS = ['name', 'surname']

    objects = UserManager()

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'пользователи'

    def __str__(self):
        return f'{self.name} {self.surname}'
