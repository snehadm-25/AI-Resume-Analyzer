import os
import jwt
import requests
from flask import jsonify
from passlib.hash import bcrypt

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GOOGLE_CLIENT_ID = os.getenv('GOOGLE_CLIENT_ID')
GOOGLE_CLIENT_SECRET = os.getenv('GOOGLE_CLIENT_SECRET')
JWT_SECRET = os.getenv('JWT_SECRET', 'change-me')


def _users_collection(app):
    return app.db['users']


def google_sign_in(data, app):
    token = data.get('token')
    if not token:
        return jsonify({'error': 'token required'}), 400
    url = f'https://oauth2.googleapis.com/tokeninfo?id_token={token}'
    resp = requests.get(url)
    if resp.status_code != 200:
        return jsonify({'error': 'invalid google token'}), 401
    payload = resp.json()
    if payload.get('aud') != GOOGLE_CLIENT_ID:
        return jsonify({'error': 'invalid client id'}), 401

    email = payload.get('email')
    name = payload.get('name')
    if not email:
        return jsonify({'error': 'email required from google'}), 400

    users = _users_collection(app)
    user = users.find_one({'email': email})
    if not user:
        user_doc = {
            'email': email,
            'name': name,
            'created_at': __import__('datetime').datetime.datetime.utcnow(),
            'google_user': True
        }
        users.insert_one(user_doc)
        user = users.find_one({'email': email})

    token = jwt.encode({'sub': str(user.get('_id')), 'exp': __import__('datetime').datetime.datetime.utcnow() + __import__('datetime').datetime.timedelta(days=7)}, JWT_SECRET, algorithm='HS256')
    return jsonify({'token': token}), 200
