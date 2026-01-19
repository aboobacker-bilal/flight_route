from django.urls import path
from .views import (
    HomeView,
    AddRouteView,
    FindNthNodeView,
    LongestRouteView,
    ShortestRouteView
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('add/', AddRouteView.as_view(), name='add'),
    path('nth/', FindNthNodeView.as_view(), name='nth'),
    path('long/', LongestRouteView.as_view(), name='long'),
    path('short/', ShortestRouteView.as_view(), name='short'),
]
