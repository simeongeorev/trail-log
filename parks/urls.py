from django.urls import path, include
from .views import ParkListView, ParkDetailView, ParkCreateView, ParkUpdateView, ParkDeleteView

urlpatterns = [
    path('', ParkListView.as_view(), name='park-list'),
    path('add/', ParkCreateView.as_view(), name='park-create'),
    path('<int:pk>/', include([
        path('', ParkDetailView.as_view(), name='park-detail'),
        path('edit/', ParkUpdateView.as_view(), name='park-edit'),
        path('delete/', ParkDeleteView.as_view(), name='park-delete'),
    ])),
]
