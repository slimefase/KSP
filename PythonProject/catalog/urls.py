from django.urls import path
from .views import (
    game_list_view,
    game_add_view,
    game_detail_view,
    game_edit_view,
    game_delete_view,
    clear_database
)

urlpatterns = [
    path('', game_list_view, name='game_list'),
    path('add/', game_add_view, name='game_add'),
    path('game/<int:pk>/', game_detail_view, name='game_detail'),
    path('game/<int:pk>/edit/', game_edit_view, name='game_edit'),
    path('game/<int:pk>/delete/', game_delete_view, name='game_delete'),
    path('clear-db/', clear_database, name='clear_db'), # Добавьте эту строку
]