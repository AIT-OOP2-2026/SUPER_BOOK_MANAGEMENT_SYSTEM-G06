from flask import Blueprint, render_template, request, redirect, url_for
from models import Book, BOOK_CATEGORIES

# Blueprintの作成
book_bp = Blueprint('book', __name__, url_prefix='/books')


@book_bp.route('/')
def list():
    books = Book.select()
    return render_template('book_list.html', title='本一覧', items=books)


@book_bp.route('/add', methods=['GET', 'POST'])
def add():
    # POSTで送られてきたデータは登録
    if request.method == 'POST':
        isbn = request.form['isbn']
        title = request.form['title']
        author = request.form['author']
        category = request.form['category']
        price = int(request.form['price'])
        stack = int(request.form['stack'])
        Book.create(
            isbn=isbn,
            title=title,
            author=author,
            category=category,
            price=price,
            stack=stack,
        )
        return redirect(url_for('book.list'))
    
    return render_template('book_add.html', categories=BOOK_CATEGORIES)


@book_bp.route('/edit/<int:book_id>', methods=['GET', 'POST'])
def edit(book_id):
    book = Book.get_or_none(Book.id == book_id)
    if not book:
        return redirect(url_for('book.list'))

    if request.method == 'POST':
        book.isbn = request.form['isbn']
        book.title = request.form['title']
        book.author = request.form['author']
        book.category = request.form['category']
        book.price = int(request.form['price'])
        book.stack = int(request.form['stack'])
        book.save()
        return redirect(url_for('book.list'))

    return render_template(
        'book_edit.html', book=book, categories=BOOK_CATEGORIES
    )
