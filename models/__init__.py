from .db import db
from .user import User
from .book import Book, BOOK_CATEGORIES
from .book_sales import BookSale
from .order import Order

# モデルのリストを定義しておくと、後でまとめて登録しやすくなります
MODELS = [
    User,
    Book,
    BookSale,
    Order,
]

# データベースの初期化関数
def initialize_database():
    db.connect()
    # アプリ起動時にデータベースを初期化し、既存データを引き継がない。
    db.execute_sql('PRAGMA foreign_keys = OFF')
    db.execute_sql('DROP TABLE IF EXISTS "order"')

    db.execute_sql('DROP TABLE IF EXISTS book_sales')
    db.execute_sql('DROP TABLE IF EXISTS book')
    db.execute_sql('DROP TABLE IF EXISTS product')
    db.execute_sql('DROP TABLE IF EXISTS user')

    db.create_tables(MODELS, safe=True)

    if Book.select().count() == 0:
        sample_books = [
            {"title": "ONE PIECE 1巻", "author": "尾田栄一郎", "isbn": "01", "category": "漫画","price": 1000, "stack": 5},
            {"title": "週刊少年ジャンプ", "author": "集英社", "isbn": "02", "category": "雑誌", "price": 200, "stack": 3},
            {"title": "こころ", "author": "夏目漱石", "isbn": "03", "category": "文庫", "price": 800, "stack": 8},
            {"title": "Python入門", "author": "山田太郎", "isbn": "04", "category": "その他", "price": 1500, "stack": 2},
            {"title": "Flask実践ガイド", "author": "佐藤花子", "isbn": "05", "category": "その他", "price": 2500, "stack": 10},
        ]
        Book.insert_many(sample_books).execute()


    db.close()
