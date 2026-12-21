from urllib.parse import quote_plus

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import PasswordChangeView, RedirectURLMixin
from django.shortcuts import redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView, DetailView, FormView, ListView, UpdateView,
)

from .forms import LoginForm, ProfileForm, RegistrationForm
from .models import Skill, User


class RegisterView(CreateView):
    form_class = RegistrationForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('users:login')


class UserLoginView(RedirectURLMixin, FormView):
    form_class = LoginForm
    template_name = 'users/login.html'
    next_page = 'projects:list'

    def form_valid(self, form):
        user = authenticate(self.request, **form.cleaned_data)
        if user is None:
            form.add_error(None, 'Неверный email или пароль')
            return self.form_invalid(form)
        login(self.request, user)
        return super().form_valid(form)


def logout_view(request):
    logout(request)
    return redirect('projects:list')


class ProfileView(DetailView):
    model = User
    template_name = 'users/user-details.html'


class EditProfileView(LoginRequiredMixin, UpdateView):
    login_url = 'users:login'
    form_class = ProfileForm
    template_name = 'users/edit_profile.html'

    def get_object(self):
        return self.request.user

    def get_success_url(self):
        return reverse('users:profile', args=[self.object.pk])


class ChangePasswordView(LoginRequiredMixin, PasswordChangeView):
    login_url = 'users:login'
    template_name = 'users/change_password.html'

    def get_success_url(self):
        return reverse('users:profile', args=[self.request.user.pk])


class UserListView(ListView):
    template_name = 'users/participants.html'
    context_object_name = 'participants'
    paginate_by = 12

    def get_queryset(self):
        users = User.objects.order_by('-pk')
        skill = self.request.GET.get('skill')
        if skill:
            users = users.filter(skills__name=skill)
        return users

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        skill = self.request.GET.get('skill')
        context['all_skills'] = Skill.objects.order_by('name').values_list(
            'name', flat=True
        )
        context['active_skill'] = skill
        if skill:
            context['query_prefix'] = f'skill={quote_plus(skill)}&'
        return context
