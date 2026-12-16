from django.urls import path, include
from .views import (
    TrailListView,
    TrailDetailView,
    TrailCreateView,
    TrailUpdateView,
    TrailDeleteView,
    ToggleSaveTrailView,
    SavedTrailsView,
)

urlpatterns = [
    path('', TrailListView.as_view(), name='trail-list'),
    path('add/', TrailCreateView.as_view(), name='trail-create'),
    path('saved/', SavedTrailsView.as_view(), name='trail-saved'),
    path('<int:pk>/', include([
        path('', TrailDetailView.as_view(), name='trail-detail'),
        path('edit/', TrailUpdateView.as_view(), name='trail-edit'),
        path('delete/', TrailDeleteView.as_view(), name='trail-delete'),
        path('save/', ToggleSaveTrailView.as_view(), name='trail-toggle-save'),
    ])),
]
