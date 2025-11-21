
from django.urls import path
from .views import *

urlpatterns = [
    path('get-all-players/', get_all_players_api, name='get_all_players'),
    path('insert-player/', insert_player_api, name='insert_player'),
    path('insert-team-players/', insert_team_api, name='insert_team_players'),
    path('update-player/<int:pk>/',update_player_api, name='update_player_api'),
    path('update_partial_player/<int:pk>/',update_partial_player_api , name='update_player_partial_api'),
    path('delete-player/<int:pk>/',delete_player_api , name='delete_player_api'),
    path('get-one-player/<int:pk>/',get_player_api , name='get_player_api'),
    path('get-player-by-runs/<int:runs>/',get_players_by_runs , name='get_players_by_runs'),
    path('players_search/<str:name>/', search_players_by_name, name='search_players_by_name'),

]
