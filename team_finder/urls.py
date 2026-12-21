from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from projects.views import index

urlpatterns = [
    path("projects/", include("projects.urls")),
    path("admin/", admin.site.urls),
    path("users/", include("users.urls")),
    path("", index),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
