from django.urls import path

from apps.views import HomePageView, AboutListView

urlpatterns = [
       path('', HomePageView.as_view(), name='home'),
       path('about/', AboutListView.as_view(), name='about'),
]
