'''Define URL patterns from fire tracker.'''

from django.urls import path

from . import views

app_name = 'fire_tracker'
urlpatterns = [
    # Home page
    path('', views.index, name='index'),
]