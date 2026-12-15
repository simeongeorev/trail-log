from django.urls import path, include
from .views import (
    ConditionReportCreateView,
    ConditionReportUpdateView,
    ConditionReportDeleteView,
    TrailReviewCreateView,
    TrailReviewUpdateView,
    TrailReviewDeleteView,
)

urlpatterns = [
    path('trail/<int:trail_pk>/report/add/', ConditionReportCreateView.as_view(), name='condition-create'),
    path('report/<int:pk>/', include([
        path('edit/', ConditionReportUpdateView.as_view(), name='condition-edit'),
        path('delete/', ConditionReportDeleteView.as_view(), name='condition-delete'),
    ])),


    path('trail/<int:trail_pk>/review/add/', TrailReviewCreateView.as_view(), name='review-create'),
    path('review/<int:pk>/', include([
        path('edit/', TrailReviewUpdateView.as_view(), name='review-edit'),
        path('delete/', TrailReviewDeleteView.as_view(), name='review-delete'),
    ])),
]