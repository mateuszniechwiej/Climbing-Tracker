from rest_framework import serializers
from django.db import transaction

from .models import Climb, ClimbingSession

class ClimbSerializer(serializers.ModelSerializer):
    class Meta:
        model = Climb
        fields = ["id", "color", "grade_difficulty", "count"]

class ClimbingSessionSerializer(serializers.ModelSerializer):
    climbs = ClimbSerializer(many=True, allow_empty=False)

    class Meta:
        model = ClimbingSession
        fields = ["id", "date", "duration", "notes", "climbs"]

    @transaction.atomic
    def create(self, validated_data):
        climbs_data = validated_data.pop("climbs")
        session = ClimbingSession.objects.create(**validated_data)

        for climb_data in climbs_data:
            Climb.objects.create(session=session, **climb_data)

        return session
