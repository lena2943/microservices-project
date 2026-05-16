from flask import Flask, jsonify
import os

app = Flask(__name__)
SERVICE_PORT = os.getenv('PORT', 5002)

@app.route('/')
def home():
    return jsonify({
        'message': 'Сервис заказов работает',
        'service': 'order-service'
    })

@app.route('/orders')
def get_orders():
    orders = [
        {
            'id': 101,
            'user_id': 1,
            'product': 'Ноутбук',
            'price': 50000,
            'status': 'доставлен',
            'date': '2024-01-15'
        },
        {
            'id': 102,
            'user_id': 2,
            'product': 'Смартфон',
            'price': 30000,
            'status': 'в обработке',
            'date': '2024-01-16'
        },
        {
            'id': 103,
            'user_id': 1,
            'product': 'Мышь',
            'price': 2000,
            'status': 'отправлен',
            'date': '2024-01-17'
        },
        {
            'id': 104,
            'user_id': 3,
            'product': 'Клавиатура',
            'price': 5000,
            'status': 'доставлен',
            'date': '2024-01-14'
        },
        {
            'id': 105,
            'user_id': 4,
            'product': 'Монитор',
            'price': 25000,
            'status': 'в обработке',
            'date': '2024-01-18'
        }
    ]
    return jsonify(orders)

@app.route('/orders/user/<int:user_id>')
def get_user_orders(user_id):
    orders = [
        {
            'id': 101,
            'user_id': 1,
            'product': 'Ноутбук',
            'price': 50000,
            'status': 'доставлен',
            'date': '2024-01-15'
        },
        {
            'id': 102,
            'user_id': 2,
            'product': 'Смартфон',
            'price': 30000,
            'status': 'в обработке',
            'date': '2024-01-16'
        },
        {
            'id': 103,
            'user_id': 1,
            'product': 'Мышь',
            'price': 2000,
            'status': 'отправлен',
            'date': '2024-01-17'
        },
        {
            'id': 104,
            'user_id': 3,
            'product': 'Клавиатура',
            'price': 5000,
            'status': 'доставлен',
            'date': '2024-01-14'
        },
        {
            'id': 105,
            'user_id': 4,
            'product': 'Монитор',
            'price': 25000,
            'status': 'в обработке',
            'date': '2024-01-18'
        }
    ]
    
    user_orders = [order for order in orders if order['user_id'] == user_id]
    return jsonify(user_orders)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=SERVICE_PORT)