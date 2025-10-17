
from django.contrib import admin
from django.urls import path
from main.views import *

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home, name="home"),
    path('clubs/', clubs_view, name="clubs"),
    path('latest-transfers/', latest_view, name="latest-transfers"),
    path('players/', players_view, name="players"),
    path('U-20 players/', players_20_view, name="U-20 players"),
    path('stats/', stat_view, name='stats'),
    path('tryouts/',tryouts_view, name="tryouts"),
    path('about/',about_view, name='about'),
    path('country/',country_view, name="country"),
]

urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
