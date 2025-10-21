from rest_framework import serializers
from.models import Comment, Book

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment 
        fields = "__all__"

class BookSerializer(serializers.ModelSerializer):
    like_count = serializers.SerializerMethodField()

    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'price', 'discount', 'like_count']  
    def get_like_count(self, obj):
        return obj.book_likes.count() 
    

    