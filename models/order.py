from peewee import Model, ForeignKeyField, DateTimeField, IntegerField
from .db import db
from .book import Book

class Order(Model):
    book = ForeignKeyField(Book, backref='orders')
    quantity = IntegerField()
    order_date = DateTimeField()

    class Meta:
        database = db
