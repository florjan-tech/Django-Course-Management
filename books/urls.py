from django.urls import path
from .views import BooksAPIView, BooksRetrieveUpdateDestroyView


urlpatterns = [
    path("books/", BooksAPIView.as_view(), name='books-list'),
    path("books-detail/<int:pk>", BooksRetrieveUpdateDestroyView.as_view() , name='books-detail'),
]

