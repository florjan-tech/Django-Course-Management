from rest_framework import serializers
from .models import Books
class BooksSerializer(serializers.Serializer):

    def validate_total_copies(self, value):
        if value < 0:
            raise serializers.ValidationError("Number of copies can't be negative")
        return value

    def validate_available_copies(self, value):
        if value <=0:
            raise serializers.ValidationError("Number of available copies can't be negative")
        return value

    def validate(self, data):
        if data.get("available_copies") > data.get("total_copies"):
            raise serializers.ValidationError("Available copies can't be greater than total copies")
        return data

    def create(self, validated_data):
        return Books.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.author = validated_data.get('author', instance.author)
        instance.isbn = validated_data.get('isbn', instance.isbn)
        instance.published_date = validated_data.get('published_date', instance.published_date)
        instance.total_copies = validated_data.get('total_copies', instance.total_copies)
        instance.available_copies = validated_data.get('available_copies', instance.available_copies)
        instance.save()
        return instance





