from django.contrib.auth.models import BaseUserManager


class UserManager(BaseUserManager):
    def create_user(
            self,
            email,
            name,
            surname,
            password=None,
            is_superuser=False):
        if not email or not name or not surname:
            raise ValueError(
                'У пользователя должны быть почтовый адрес, имя и фамилия'
            )
        user = self.model(
            email=self.normalize_email(email),
            name=name,
            surname=surname,
            is_staff=is_superuser,
            is_superuser=is_superuser
        )
        user.set_password(password)
        user.save()
        return user

    def create_superuser(
            self,
            email,
            name,
            surname,
            password=None,
    ):
        return self.create_user(email, name, surname, password, True)
