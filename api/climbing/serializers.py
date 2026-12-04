from rest_framework import serializers

from .models import Climb, ClimbingSession

class ClimbSerializer(serializers.ModelSerializer):
    class Meta:
        model = Climb
        fields = ["id", "color", "grade_difficulty", "count"]

class ClimbingSessionSerializer(serializers.ModelSerializer):
    climbs = ClimbSerializer(many=True, read_only=True)

    class Meta:
        model = ClimbingSession
        fields = ["id", "date", "duration", "notes", "climbs"]

