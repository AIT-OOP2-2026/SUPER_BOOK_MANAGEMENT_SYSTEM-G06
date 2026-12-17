from flask import Flask, render_template
from models import initialize_database, Book, BookSale
from models.book import BOOK_CATEGORIES
from routes import blueprints

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

# ホームページのルート
@app.route('/')
def index():
    books = Book.select().order_by(Book.isbn)
    chart_labels = [book.isbn for book in books]
    chart_data = [BookSale.get_sold_count(book.isbn) for book in books]
    category_counts = {category: 0 for category in BOOK_CATEGORIES}
    for book in books:
        if book.category in category_counts:
            category_counts[book.category] += BookSale.get_sold_count(book.isbn)

    pie_labels = list(category_counts.keys())
    pie_data = list(category_counts.values())
    return render_template(
        'index.html',
        chart_labels=chart_labels,
        chart_data=chart_data,
        pie_labels=pie_labels,
        pie_data=pie_data,
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
