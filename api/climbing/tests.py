from django.test import TestCase
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.core.exceptions import ValidationError

from .models import Climb, ClimbingSession


class ClimbingSessionTest(TestCase):
    def test_session_can_retrieve_its_climbs(self):
        user = get_user_model().objects.create_user(username="test_climber")
        session =  ClimbingSession.objects.create(
            user=user,
            date=timezone.localdate(),
            duration=60,
        )
        climb= Climb.objects.create(
            session=session,
            color="Blue",
            grade_difficulty="Hard",
            count=1
        )

        self.assertEqual(session.climbs.get(), climb)

    def test_climb_count_must_be_at_least_one(self):
        climb = Climb(count=0)

        with self.assertRaises(ValidationError):
            climb.full_clean(exclude=["session", "color", "grade_difficulty"])
            

# Create your tests here.
