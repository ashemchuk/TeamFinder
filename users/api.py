from http import HTTPStatus

from django.http import JsonResponse
from django.utils.html import escape
from rest_framework.decorators import api_view, permission_classes
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from core.constants import SKILL_SUGGESTIONS_LIMIT

from .models import Skill
from .serializers import AddSkillSerializer


@api_view(["GET"])
def skill_list(request):
    query = request.query_params.get("q", "").strip()
    skills = Skill.objects.filter(name__istartswith=query).order_by("name")
    return Response(skills.values("id", "name")[:SKILL_SUGGESTIONS_LIMIT])


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def add_skill(request, pk):
    if request.user.pk != pk:
        raise PermissionDenied("Это чужой профиль")

    serializer = AddSkillSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data

    if "skill_id" in data:
        skill = Skill.objects.filter(pk=data["skill_id"]).first()
        if skill is None:
            return JsonResponse(
                {"detail": "Навык не найден"}, status=HTTPStatus.NOT_FOUND
            )
        created = False
    else:
        name = data["name"]
        skill, created = Skill.objects.get_or_create(
            name__iexact=name,
            defaults={"name": name},
        )

    added = not request.user.skills.contains(skill)
    if added:
        request.user.skills.add(skill)

    return Response(
        {
            "id": skill.pk,
            "name": escape(skill.name),  # skills.js вставляет название в HTML.
            "skill_id": skill.pk,
            "created": created,
            "added": added,
        }
    )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def remove_skill(request, pk, skill_id):
    if request.user.pk != pk:
        raise PermissionDenied("Это чужой профиль")

    skill = request.user.skills.filter(pk=skill_id).first()
    if skill is None:
        return JsonResponse({"detail": "Навык не найден"}, status=HTTPStatus.NOT_FOUND)
    request.user.skills.remove(skill)
    return Response({"status": "ok"})
