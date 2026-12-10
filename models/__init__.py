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
    db.create_tables(MODELS, safe=True)
    db.close()
