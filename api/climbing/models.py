from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator


class ClimbingSession(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="climbing_sessions"
    )
    date = models.DateField()
    duration = models.PositiveIntegerField()
    notes = models.TextField(blank=True)
    

class Climb(models.Model):
    session = models.ForeignKey(
        ClimbingSession,
        on_delete=models.CASCADE,
        related_name="climbs"
    )
    color = models.CharField(max_length=30)
    grade_difficulty = models.CharField(max_length=20)
    count = models.PositiveIntegerField(validators=[MinValueValidator(1)])
