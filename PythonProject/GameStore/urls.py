from django.contrib import admin
from django.urls import path
from catalog.views import game_form_view, clear_database
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('add-game/', game_form_view),
    path('clear-db/', clear_database, name='clear_db')]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)