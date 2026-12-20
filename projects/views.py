from django.shortcuts import redirect
from django.views.generic import ListView

from .models import Project


def index(request):
    return redirect('project_list')


class ProjectListView(ListView):
    model = Project
    ordering = '-created_at'
    context_object_name = 'projects'
    paginate_by = 12
