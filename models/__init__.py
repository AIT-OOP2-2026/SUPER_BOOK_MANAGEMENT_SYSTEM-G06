from .db import db
from .user import User
from .book import Book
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
    db.execute_sql('DROP TABLE IF EXISTS product')
    db.create_tables(MODELS, safe=True)
    db.close()
