from django.urls import path
from . import views

urlpatterns = [
    path('', views.game_list_view, name='game_list'),
    path('add/', views.game_add_view, name='game_add'),
    path('detail/<int:pk>/', views.game_detail_view, name='game_detail'),
    path('edit/<int:pk>/', views.game_edit_view, name='game_edit'),
    path('delete/<int:pk>/', views.game_delete_view, name='game_delete'),
    path('clear/', views.clear_database, name='clear_database'),

    path('ajax/get-price/<int:pk>/', views.get_game_price_ajax, name='get_game_price_ajax'),
    path('ajax/get-detail/<int:pk>/', views.get_game_detail_ajax, name='get_game_detail_ajax'),
]