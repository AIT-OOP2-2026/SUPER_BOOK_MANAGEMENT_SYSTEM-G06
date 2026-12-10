from flask import Blueprint, render_template, request, redirect, url_for
from models import Order, Book
from datetime import datetime

# Blueprintの作成
order_bp = Blueprint('order', __name__, url_prefix='/orders')


@order_bp.route('/')
def list():
    orders = Order.select()
    return render_template('order_list.html', title='注文一覧', items=orders)


@order_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        isbn = request.form['isbn']
        quantity = request.form['quantity']
        book = Book.get(Book.isbn == isbn)
        order_date = datetime.now()
        Order.create(book=book, quantity=quantity, order_date=order_date)
        return redirect(url_for('order.list'))
    
    books = Book.select()
    return render_template('order_add.html', books=books)


@order_bp.route('/edit/<int:order_id>', methods=['GET', 'POST'])
def edit(order_id):
    order = Order.get_or_none(Order.id == order_id)
    if not order:
        return redirect(url_for('order.list'))

    if request.method == 'POST':
        isbn = request.form['isbn']
        quantity = request.form['quantity']
        order.book = Book.get(Book.isbn == isbn)
        order.quantity = quantity
        order.save()
        return redirect(url_for('order.list'))

    books = Book.select()
    return render_template('order_edit.html', order=order, books=books)
