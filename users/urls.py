from django.urls import path

from . import api, views

app_name = "users"

urlpatterns = [
    path("register/", views.RegisterView.as_view(), name="register"),
    path("login/", views.UserLoginView.as_view(), name="login"),
    path("logout/", views.logout_view, name="logout"),
    path(
        "change-password/", views.ChangePasswordView.as_view(), name="change_password"
    ),
    path("edit-profile/", views.EditProfileView.as_view(), name="edit_profile"),
    path("list/", views.UserListView.as_view(), name="list"),
    path(
        "<int:pk>/skills/<int:skill_id>/remove/", api.remove_skill, name="remove_skill"
    ),
    path("<int:pk>/skills/add/", api.add_skill, name="add_skill"),
    path("skills/", api.skill_list, name="skill_list"),
    path("<int:pk>/", views.ProfileView.as_view(), name="profile"),
]
