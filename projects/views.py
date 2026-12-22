from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from core.constants import PAGE_SIZE

from .forms import ProjectForm
from .models import Project


def index(request):
    return redirect("projects:list")


class ProjectListView(ListView):
    queryset = Project.objects.select_related("owner")
    context_object_name = "projects"
    paginate_by = PAGE_SIZE


class ProjectDetailView(DetailView):
    queryset = Project.objects.select_related("owner")
    template_name = "projects/project-details.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        project = self.object
        user = self.request.user
        if (
            project.status == Project.Status.CLOSED
            and user.is_authenticated
            and user.pk != project.owner_id
            and not project.participants.contains(user)
        ):
            context["user"] = None
        return context


class ProjectCreateView(LoginRequiredMixin, CreateView):
    login_url = "users:login"
    form_class = ProjectForm
    template_name = "projects/create-project.html"
    extra_context = {"is_edit": False}

    def form_valid(self, form):
        form.instance.owner = self.request.user
        self.object = form.save()
        self.object.participants.add(self.request.user)
        return redirect("projects:detail", pk=self.object.pk)


class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    login_url = "users:login"
    form_class = ProjectForm
    template_name = "projects/create-project.html"
    extra_context = {"is_edit": True}

    def get_queryset(self):
        return self.request.user.owned_projects.all()

    def get_success_url(self):
        return reverse("projects:detail", args=[self.object.pk])
