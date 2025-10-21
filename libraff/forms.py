from django import forms
from.models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book 
        fields = ["title",  "isbn",  "comment",  "price",  "discount",  "has_stock",  "genre",  "image"]

