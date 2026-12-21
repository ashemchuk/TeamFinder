from urllib.parse import urlparse

from django.core.exceptions import ValidationError


def validate_github_url(value):
    try:
        hostname = urlparse(value).hostname
    except ValueError:
        raise ValidationError("Некорректная ссылка")

    if hostname not in ("github.com", "www.github.com"):
        raise ValidationError("Ссылка должна вести на GitHub")
