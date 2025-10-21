from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    BookViewSet,
    CommentViewSet,
    book_list,
    create_book,
    update_book,
    delete_book
)



router = DefaultRouter()
router.register(r'books', BookViewSet, basename='book')
router.register(r'comments', CommentViewSet, basename='comment')

urlpatterns = [
    path('api/', include(router.urls)),

    path('', book_list, name='book_list'),
    path('create/', create_book, name='create_book'),
    path('update/<int:pk>/', update_book, name='update_book'),
    path('delete/<int:pk>/', delete_book, name='delete_book'),
]
