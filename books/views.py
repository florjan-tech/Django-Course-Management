from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Books
from .serializers import BooksSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404


class BooksAPIView(APIView):
    def get(self, request):
        books = Books.objects.all()
        serializer = BooksSerializer(books, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BooksSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class BooksRetrieveUpdateDestroyView(APIView):


   def get_object(self, pk):
       return get_object_or_404(Books, pk=pk)


   def get(self, request, pk):
       books = self.get_object(pk)
       serializer = BooksSerializer(books)
       return Response(serializer.data, status=status.HTTP_200_OK)


   def put(self, request, pk):
       books = self.get_object(pk)
       serializer = BooksSerializer(books, data=request.data)


       if serializer.is_valid():
           serializer.save()
           return Response(serializer.data, status=status.HTTP_200_OK)


       return Response(
           serializer.errors,
           status=status.HTTP_400_BAD_REQUEST
       )


   def delete(self, request, pk):
       books = self.get_object(pk)
       books.delete()
       return Response(
           {"message": "books deleted successfully"},
           status=status.HTTP_204_NO_CONTENT
       )
