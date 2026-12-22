from http import HTTPStatus

from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Project


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def complete_project(request, pk):
    project = Project.objects.filter(pk=pk).first()
    if project is None:
        return JsonResponse({"detail": "Проект не найден"}, status=HTTPStatus.NOT_FOUND)

    if project.owner_id != request.user.pk:
        raise PermissionDenied("Вы не автор проекта")
    if project.status != Project.Status.OPEN:
        raise ValidationError("Проект уже закрыт")

    project.status = Project.Status.CLOSED
    project.save(update_fields=["status"])
    return Response({"status": "ok", "project_status": project.status})


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def toggle_participation(request, pk):
    project = Project.objects.filter(pk=pk).first()
    if project is None:
        return JsonResponse({"detail": "Проект не найден"}, status=HTTPStatus.NOT_FOUND)

    if project.owner_id == request.user.pk:
        raise PermissionDenied("Вы автор проекта")

    if project.participants.contains(request.user):
        project.participants.remove(request.user)
        participant = False
    else:
        if project.status == Project.Status.CLOSED:
            raise ValidationError("Проект закрыт")
        project.participants.add(request.user)
        participant = True

    return Response({"status": "ok", "participant": participant})
