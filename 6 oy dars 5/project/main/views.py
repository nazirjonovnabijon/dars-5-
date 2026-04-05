
from django.shortcuts import render
from django.http import HttpResponse
from .models import Genre , Movie


def home(request):
    
    genres = Genre.objects.all()
    movies = Movie.objects.all() 
   

    context = {
        "genres" : genres ,
        "movies" : movies
    }
   
    return render(request , "main/index.html" , context)

def movie_detail(request , movie_id : int):

    movie = Movie.objects.get(id = movie_id)

    context = {
        "movie" : movie
    }
    return render(request , "main/detail.html" , context)

def movie_by_genre(request , genre_id : int):

    genres = Genre.objects.all()
    movies = Movie.objects.filter(genre_id = genre_id)

    context = {
        "genres" : genres ,
        "movies" : movies
    }

    return render(request , "main/index.html" , context)

    

   
