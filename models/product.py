"""Legacy compatibility module for the untouched Order model."""

from .book import Book

# Order currently imports Product. Keep that import working while the
# application uses Book and the database uses the book table.
Product = Book
