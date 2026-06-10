from django.urls import path
from . import views

urlpatterns = [
    path('games/', views.api_games, name='api_games'),
    path('games/<int:rawg_id>/', views.api_game_detail, name='api_game_detail'),
    path('telemetry/', views.api_telemetry, name='api_telemetry'),
    path('blockchain/wallet/', views.api_blockchain_wallet, name='api_blockchain_wallet'),
    path('blockchain/mint/', views.api_blockchain_mint, name='api_blockchain_mint'),
]
