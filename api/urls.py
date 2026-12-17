from django.urls import path, include
from .views import (
    TrailListAPIView,
    ConditionReportListCreateAPIView,
    ConditionReportDetailAPIView,
)

urlpatterns = [
    path('trails/', include([
        path('', TrailListAPIView.as_view(), name='api-trail-list'),
        path('<int:trail_pk>/conditions/', ConditionReportListCreateAPIView.as_view(), name='api-condition-list'),
    ])),
    path('conditions/<int:pk>/', ConditionReportDetailAPIView.as_view(), name='api-condition-detail'),
]