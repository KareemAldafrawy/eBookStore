from django.shortcuts import render
from .models import Book

def book_list(request):
    # Fetch all available books from the database
    books = Book.objects.all()
    return render(request, 'ElMaktaba/book_list.html', {'books': books})