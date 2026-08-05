import os
from functools import wraps
from flask import request, jsonify, current_app
import jwt
from bson import ObjectId
from dotenv import load_dotenv

load_dotenv()
JWT_SECRET = os.getenv('JWT_SECRET', 'change-me')


def auth_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get('Authorization', '')
        parts = auth_header.split()
        if len(parts) != 2 or parts[0].lower() != 'bearer':
            return jsonify({'error': 'authorization header required'}), 401

        token = parts[1]
        try:
            payload = jwt.decode(token, JWT_SECRET, algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'token expired'}), 401
        except Exception:
            return jsonify({'error': 'invalid token'}), 401

        user = current_app.db['users'].find_one({'_id': ObjectId(payload.get('sub'))}, {'password': 0})
        if not user:
            return jsonify({'error': 'user not found'}), 404

        request.user = user
        return fn(*args, **kwargs)

    return wrapper
