from django.shortcuts import render, redirect, get_object_or_404
from.models import Comment, Book, Like
from.tasks import send_created_book_email
from.serializers import CommentSerializer, BookSerializer
from rest_framework import viewsets
from rest_framework.decorators import action
from.forms import BookForm
from rest_framework.response import Response

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    @action(detail=True, methods=['post'])
    def toggle_book_like_count(self, request, pk=None):
        book = self.get_object()
        like = Like.objects.filter(book=book).first()

        if like:
            like.delete()
            message = "Unliked Book"
        else:
            Like.objects.create(book=book)
            message = "Liked Successfully"

        return Response({"message": message,  "like_count": book.book_likes.count()})
    
#Book CRUD:

def book_list(request):
    books = Book.objects.all().order_by('-created_at')
    return render(request,  "book_list.html",  {"books": books})

def create_book(request):
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save()
            send_created_book_email.delay(book.title)
            return redirect("book_list")
    else:
        form = BookForm()  # GET sorğusu üçün form yaradılır

    return render(request, "create_book.html", {"form": form})
def update_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            return redirect("book_list")
    else:
        form = BookForm(instance=book)
    
    return render(request,  "update_book.html",  {"form": form})
    
def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect("book_list")
    return render(request,  "delete_book.html",  {"book": book})