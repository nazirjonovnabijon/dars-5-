from django.db import models

class Genre(models.Model):

    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name

class Movie(models.Model):

    name = models.CharField(max_length=200)
    views = models.IntegerField(default=0)
    image = models.ImageField("images/" , blank=True , null=True)
    genre = models.ForeignKey(Genre ,on_delete = models.CASCADE )

    def __str__(self):
        return self.name