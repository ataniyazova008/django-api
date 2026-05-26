from django.db import models

# Create your models here.

from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField()

    def __str__(self):
        return self.name


class Film(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    title = models.CharField(max_length=255)
    year = models.IntegerField()
    director = models.CharField(max_length=255)
    rating = models.DecimalField(max_digits=3, decimal_places=1)
    duration = models.IntegerField()
    country = models.CharField(max_length=100)
    poster_url = models.URLField()
    description = models.TextField()
    highlight = models.TextField()