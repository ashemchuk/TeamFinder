from django.urls import path

from . import api, views

app_name = "projects"

urlpatterns = [
    path("list/", views.ProjectListView.as_view(), name="list"),
    path("create-project/", views.ProjectCreateView.as_view(), name="create"),
    path(
        "<int:pk>/toggle-participate/",
        api.toggle_participation,
        name="toggle_participate",
    ),
    path("<int:pk>/complete/", api.complete_project, name="complete"),
    path("<int:pk>/edit/", views.ProjectUpdateView.as_view(), name="edit"),
    path("<int:pk>/", views.ProjectDetailView.as_view(), name="detail"),
]
