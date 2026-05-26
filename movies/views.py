from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Film, Category
from .serializers import FilmSerializer, CategorySerializer


class FilmListAPIView(generics.ListAPIView):
    queryset = Film.objects.all()
    serializer_class = FilmSerializer


class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer