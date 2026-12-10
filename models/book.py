from peewee import Model, CharField, IntegerField
from .db import db

class Book(Model):
    isbn = CharField()
    title = CharField()
    author = CharField()
    category = CharField()
    stack = IntegerField()

    class Meta:
        database = db
