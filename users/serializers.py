from rest_framework import serializers


class AddSkillSerializer(serializers.Serializer):
    skill_id = serializers.IntegerField(min_value=1, required=False)
    name = serializers.CharField(max_length=124, required=False)

    def validate(self, data):
        if len(self.initial_data) != 1 or not data:
            raise serializers.ValidationError('Укажите skill_id или name')
        if 'name' in data and not isinstance(self.initial_data['name'], str):
            raise serializers.ValidationError('Название должно быть строкой')
        return data
