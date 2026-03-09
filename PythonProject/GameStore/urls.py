from django.contrib import admin
from django.urls import (path)
from catalog.views import game_form_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('add-game/', game_form_view),
]