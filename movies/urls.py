from django.urls import path
from .views import FilmListAPIView, CategoryListAPIView

urlpatterns = [
    path('films', FilmListAPIView.as_view()),
    path('categories', CategoryListAPIView.as_view()),
]