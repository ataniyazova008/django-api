from rest_framework import serializers
from .models import Category, Film


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class FilmSerializer(serializers.ModelSerializer):
    category = CategorySerializer()

    class Meta:
        model = Film
        fields = '__all__'