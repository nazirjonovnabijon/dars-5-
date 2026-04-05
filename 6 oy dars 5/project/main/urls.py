from django.urls import path
from .views import *

urlpatterns = [
    path("" , home , name="home"),
    path("genre/<int:genre_id>/" , movie_by_genre , name="movie_by_genre"),
    path("detail/<int:movie_id>/", movie_detail, name="detail"),
]


