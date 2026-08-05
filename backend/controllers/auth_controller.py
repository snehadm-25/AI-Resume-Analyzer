import os
import datetime
from flask import jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import jwt

JWT_SECRET = os.getenv('JWT_SECRET', 'change-me')

def _users_collection(app):
    return app.db['users']

def register_user(data, app):
    users = _users_collection(app)
    email = data.get('email')
    password = data.get('password')
    name = data.get('name', '')
    if not email or not password:
        return jsonify({'error': 'email and password required'}), 400
    if users.find_one({'email': email}):
        return jsonify({'error': 'user exists'}), 409
    hashed = generate_password_hash(password)
    user = {
        'email': email,
        'password': hashed,
        'name': name,
        'created_at': datetime.datetime.utcnow()
    }
    insert_result = users.insert_one(user)
    
    # Send simulated welcome email
    try:
        from services.email_service import send_welcome_email
        send_welcome_email(email, name)
    except Exception as e:
        print(f"Failed to send welcome email: {e}")
        
    token = jwt.encode(
        {'sub': str(insert_result.inserted_id), 'exp': datetime.datetime.utcnow() + datetime.timedelta(days=7)},
        JWT_SECRET,
        algorithm='HS256'
    )
    return jsonify({'token': token}), 201

def login_user(data, app):
    users = _users_collection(app)
    email = data.get('email')
    password = data.get('password')
    if not email or not password:
        return jsonify({'error': 'email and password required'}), 400
    user = users.find_one({'email': email})
    if not user or not check_password_hash(user.get('password'), password):
        return jsonify({'error': 'invalid credentials'}), 401
    token = jwt.encode(
        {'sub': str(user.get('_id')), 'exp': datetime.datetime.utcnow() + datetime.timedelta(days=7)},
        JWT_SECRET,
        algorithm='HS256'
    )
    return jsonify({'token': token}), 200
