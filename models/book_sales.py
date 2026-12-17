from peewee import Model, CharField, IntegerField
from .db import db


class BookSale(Model):
    isbn = CharField(unique=True)
    sold_count = IntegerField(default=0)

    @classmethod
    def get_by_isbn(cls, isbn):
        return cls.get_or_none(cls.isbn == isbn)

    @classmethod
    def get_sold_count(cls, isbn):
        sale = cls.get_by_isbn(isbn)
        return sale.sold_count if sale else 0

    @classmethod
    def add_sold_count(cls, isbn, count):
        sale, _ = cls.get_or_create(isbn=isbn, defaults={'sold_count': 0})
        sale.sold_count += count
        sale.save()
        return sale

    class Meta:
        table_name = 'book_sales'
        database = db
