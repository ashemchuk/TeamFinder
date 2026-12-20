from django.core.validators import RegexValidator


phone_validator = RegexValidator(
    regex=r'^(?:\+7|8)[0-9]{10}\Z',
    message='Введите номер в формате +7XXXXXXXXXX или 8XXXXXXXXXX.',
)
