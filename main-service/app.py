from flask import Flask, jsonify
import requests
import os

app = Flask(__name__)

USER_SERVICE_URL = os.getenv('USER_SERVICE_URL', 'http://user-service:5001')
ORDER_SERVICE_URL = os.getenv('ORDER_SERVICE_URL', 'http://order-service:5002')

@app.route('/')
def home():
    return jsonify({
        'message': 'Главный сервис работает',
        'service': 'main-service'
    })

@app.route('/api/users')
def get_users():
    try:
        response = requests.get(f'{USER_SERVICE_URL}/users')
        return jsonify(response.json())
    except:
        return jsonify({'error': 'Сервис пользователей недоступен'}), 500

@app.route('/api/orders')
def get_orders():
    try:
        response = requests.get(f'{ORDER_SERVICE_URL}/orders')
        return jsonify(response.json())
    except:
        return jsonify({'error': 'Сервис заказов недоступен'}), 500

@app.route('/api/all-info')
def get_all_info():
    """Получает информацию от обоих микросервисов"""
    result = {
        'status': 'success',
        'users': [],
        'orders': []
    }
    
    try:
        users_response = requests.get(f'{USER_SERVICE_URL}/users')
        result['users'] = users_response.json()
    except:
        result['users'] = {'error': 'Сервис пользователей недоступен'}
    
    try:
        orders_response = requests.get(f'{ORDER_SERVICE_URL}/orders')
        result['orders'] = orders_response.json()
    except:
        result['orders'] = {'error': 'Сервис заказов недоступен'}
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)