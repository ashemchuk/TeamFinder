from rest_framework import serializers

from core.constants import SKILL_NAME_MAX_LENGTH


class AddSkillSerializer(serializers.Serializer):
    skill_id = serializers.IntegerField(min_value=1, required=False)
    name = serializers.CharField(max_length=SKILL_NAME_MAX_LENGTH, required=False)

    def validate(self, data):
        if len(self.initial_data) != 1 or not data:
            raise serializers.ValidationError("Укажите skill_id или name")
        if "name" in data and not isinstance(self.initial_data["name"], str):
            raise serializers.ValidationError("Название должно быть строкой")
        return data
