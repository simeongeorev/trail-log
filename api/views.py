from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly

from conditions.models import ConditionReport
from trails.models import Trail
from .permissions import IsAuthorOrReadOnly
from .serializers import ConditionReportSerializer, TrailSerializer


class TrailListAPIView(generics.ListAPIView):
    serializer_class = TrailSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs = Trail.objects.select_related('park').prefetch_related('features')
        difficulty = self.request.GET.get('difficulty')
        park_id = self.request.GET.get('park')

        if difficulty:
            qs = qs.filter(difficulty=difficulty)
        if park_id:
            qs = qs.filter(park_id=park_id)

        return qs


class ConditionReportListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = ConditionReportSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return ConditionReport.objects.filter(trail_id=self.kwargs['trail_pk'])

    def perform_create(self, serializer):
        trail = get_object_or_404(Trail, pk=self.kwargs['trail_pk'])
        serializer.save(trail=trail, author=self.request.user)


class ConditionReportDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ConditionReport.objects.all()
    serializer_class = ConditionReportSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]