from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView
from rest_framework.permissions import IsAuthenticated

from .models import ClimbingSession
from .serializers import ClimbingSessionSerializer

class ClimbingSessionsListView(ListCreateAPIView):
    serializer_class = ClimbingSessionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            ClimbingSession.objects
            .filter(user=self.request.user)
            .prefetch_related("climbs")
            .order_by("-date", "-id")
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    


# Create your views here.
