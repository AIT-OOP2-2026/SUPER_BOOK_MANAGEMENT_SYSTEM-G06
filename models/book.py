from peewee import Model, CharField, IntegerField
from .db import db

BOOK_CATEGORIES = ('漫画', '雑誌', '文庫', 'その他')

class Book(Model):
    isbn = CharField()
    title = CharField()
    author = CharField()
    category = CharField()
    price = IntegerField(default=0)
    stack = IntegerField()

    class Meta:
        database = db
