from django.urls import path
from .views import CampaignCreateView

urlpatterns = [
    path('add/', CampaignCreateView.as_view(), name='add-campaign'),
]
