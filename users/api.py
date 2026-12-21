from django.shortcuts import get_object_or_404
from django.utils.html import escape
from rest_framework.decorators import api_view, permission_classes
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Skill
from .serializers import AddSkillSerializer


@api_view(["GET"])
def skill_list(request):
    query = request.query_params.get("q", "").strip()
    skills = Skill.objects.filter(name__istartswith=query).order_by("name")
    return Response(skills.values("id", "name")[:10])


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def add_skill(request, pk):
    if request.user.pk != pk:
        raise PermissionDenied("Это чужой профиль")

    serializer = AddSkillSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data

    if "skill_id" in data:
        skill = get_object_or_404(Skill, pk=data["skill_id"])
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

    skill = get_object_or_404(request.user.skills, pk=skill_id)
    request.user.skills.remove(skill)
    return Response({"status": "ok"})
