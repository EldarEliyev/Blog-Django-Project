from django.db import models

class Comment(models.Model):
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.comment
    

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=35)
    isbn = models.CharField(max_length=50, unique=True)
    publication_year = models.IntegerField(default=0)
    genre = models.CharField(max_length=30)
    pages = models.PositiveIntegerField(default=0)
    available_copies = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    image = models.ImageField(upload_to="book_image/", null=True, blank=True)
    price = models.PositiveIntegerField(default=0)
    discount = models.PositiveIntegerField(default=0)  # faiz ilə endirim
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, null=True, blank=True)
    has_stock = models.BooleanField(default=False)

    def __str__(self):
        return self.title
    
    def discounted_price(self):
        if self.discount > 0:
            discount_factor = 1 - (self.discount / 100)
            return round(self.price * discount_factor, 2)  # 2 onluq rəqəm
        return self.price
    

class Like(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="book_likes")

    def __str__(self):
        return str(self.book)
