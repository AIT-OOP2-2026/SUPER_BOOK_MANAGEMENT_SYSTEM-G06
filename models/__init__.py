from .db import db
from .user import User
from .book import Book, BOOK_CATEGORIES
from .order import Order

# モデルのリストを定義しておくと、後でまとめて登録しやすくなります
MODELS = [
    User,
    Book,
    Order,
]

# データベースの初期化関数
def initialize_database():
    db.connect()
    # Replace the legacy Product table with the new Book table.
    db.execute_sql('PRAGMA foreign_keys = OFF')
    db.execute_sql('DROP TABLE IF EXISTS product')
    order_columns = {
        row[1] for row in db.execute_sql('PRAGMA table_info("order")').fetchall()
    }
    if 'product_id' in order_columns and 'book_id' not in order_columns:
        db.execute_sql('ALTER TABLE "order" RENAME COLUMN product_id TO book_id')
    if order_columns and 'quantity' not in order_columns:
        db.execute_sql(
            'ALTER TABLE "order" ADD COLUMN quantity INTEGER NOT NULL DEFAULT 1'
        )
    book_columns = {
        row[1] for row in db.execute_sql('PRAGMA table_info("book")').fetchall()
    }
    if book_columns and 'price' not in book_columns:
        db.execute_sql(
            'ALTER TABLE "book" ADD COLUMN price INTEGER NOT NULL DEFAULT 0'
        )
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
