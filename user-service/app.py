from flask import Flask, jsonify
import os

app = Flask(__name__)
SERVICE_PORT = os.getenv('PORT', 5001)

@app.route('/')
def home():
    return jsonify({
        'message': 'Сервис пользователей работает',
        'service': 'user-service'
    })

@app.route('/users')
def get_users():
    users = [
        {'id': 1, 'name': 'Иван Иванов', 'email': 'ivan@example.com', 'role': 'admin'},
        {'id': 2, 'name': 'Мария Петрова', 'email': 'maria@example.com', 'role': 'user'},
        {'id': 3, 'name': 'Алексей Сидоров', 'email': 'alex@example.com', 'role': 'moderator'},
        {'id': 4, 'name': 'Елена Смирнова', 'email': 'elena@example.com', 'role': 'user'},
        {'id': 5, 'name': 'Дмитрий Козлов', 'email': 'dmitry@example.com', 'role': 'user'}
    ]
    return jsonify(users)

@app.route('/users/<int:user_id>')
def get_user(user_id):
    users = {
        1: {'id': 1, 'name': 'Иван Иванов', 'email': 'ivan@example.com', 'role': 'admin'},
        2: {'id': 2, 'name': 'Мария Петрова', 'email': 'maria@example.com', 'role': 'user'},
        3: {'id': 3, 'name': 'Алексей Сидоров', 'email': 'alex@example.com', 'role': 'moderator'},
        4: {'id': 4, 'name': 'Елена Смирнова', 'email': 'elena@example.com', 'role': 'user'},
        5: {'id': 5, 'name': 'Дмитрий Козлов', 'email': 'dmitry@example.com', 'role': 'user'}
    }
    
    user = users.get(user_id)
    if user:
        return jsonify(user)
    return jsonify({'error': 'Пользователь не найден'}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=SERVICE_PORT)