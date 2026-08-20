# app/routes.py
from flask import Blueprint, jsonify, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from datetime import datetime
from . import db, bcrypt
from .model import User, Room, Booking, Review, Sale

main = Blueprint('main', __name__)

@main.route('/')
def index():
    rooms = Room.query.filter_by(available=True).limit(6).all()
    return render_template('index.html', rooms=rooms)

@main.route('/rooms')
def rooms():
    all_rooms = Room.query.all()
    return render_template('rooms.html', rooms=all_rooms)

@main.route('/room/<int:room_id>')
def room_detail(room_id):
    room = Room.query.get_or_404(room_id)
    reviews = Review.query.filter_by(room_id=room_id).all()
    return render_template('room_detail.html', room=room, reviews=reviews)

@main.route('/book/<int:room_id>', methods=['POST'])
@login_required
def book_room(room_id):
    if request.method == 'POST':
        room = Room.query.get_or_404(room_id)
        try:
            check_in = datetime.fromisoformat(request.form['check_in'])
            check_out = datetime.fromisoformat(request.form['check_out'])
        except (KeyError, ValueError):
            check_in = check_out = None

        if check_in and check_out and check_out > check_in:
        # Calculate total price (simplified)
            nights = (check_out - check_in).days
        total = nights * room.price_per_night
        booking = Booking(
            user_id=current_user.id,
            room_id=room.id,
            check_in=check_in,
            check_out=check_out,
            total_price=total
        )
        db.session.add(booking)
        db.session.commit()
        flash('Booking confirmed!', 'success')
        return redirect(url_for('main.dashboard'))
    flash('Booking failed. Please check dates.', 'danger')
    return redirect(url_for('main.room_detail', room_id=room_id))

@main.route('/dashboard')
@login_required
def dashboard():
    bookings = Booking.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', bookings=bookings)


@main.route('/api/sales', methods=['POST'])
def create_sale():
    data = request.get_json(silent=True) or {}
    customer_name = str(data.get('customer_name', '')).strip()
    items = data.get('items')
    total = data.get('total')

    if not customer_name or not isinstance(items, list) or not items:
        return jsonify({'error': 'Customer and items are required.'}), 400
    try:
        total = float(total)
    except (TypeError, ValueError):
        return jsonify({'error': 'A valid total is required.'}), 400
    if total < 0:
        return jsonify({'error': 'Total cannot be negative.'}), 400

    sale = Sale(
        order_reference=f'ORD-{datetime.utcnow().strftime("%Y%m%d%H%M%S%f")}',
        customer_name=customer_name,
        items=items,
        total=total,
    )
    db.session.add(sale)
    db.session.commit()
    return jsonify({'order_reference': sale.order_reference}), 201

# Authentication routes (login, register, logout) ...
# Admin routes (manage rooms, bookings) ...
# Review submission route ...