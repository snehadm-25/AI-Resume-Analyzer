import os
import uuid
import datetime
from flask import jsonify

PASSWORD_RESET_EXPIRY_MINUTES = 30


def _users_collection(app):
    return app.db['users']


def forgot_password(data, app):
    email = data.get('email')
    if not email:
        return jsonify({'error': 'email required'}), 400

    users = _users_collection(app)
    user = users.find_one({'email': email})
    if not user:
        return jsonify({'message': 'If the email exists, a reset link will be sent'}), 200

    token = uuid.uuid4().hex
    expires_at = datetime.datetime.utcnow() + datetime.timedelta(minutes=PASSWORD_RESET_EXPIRY_MINUTES)
    users.update_one({'email': email}, {'$set': {'password_reset_token': token, 'password_reset_expires': expires_at}})
    # In a real production app, send token via email here.
    return jsonify({'message': 'Reset token generated', 'reset_token': token}), 200


def reset_password(data, app):
    token = data.get('token')
    password = data.get('password')
    if not token or not password:
        return jsonify({'error': 'token and new password required'}), 400

    users = _users_collection(app)
    user = users.find_one({'password_reset_token': token})
    if not user:
        return jsonify({'error': 'invalid or expired token'}), 400

    if user.get('password_reset_expires') and user['password_reset_expires'] < datetime.datetime.utcnow():
        return jsonify({'error': 'token expired'}), 400

    from werkzeug.security import generate_password_hash
    users.update_one({'_id': user['_id']}, {'$set': {'password': generate_password_hash(password)}, '$unset': {'password_reset_token': '', 'password_reset_expires': ''}})
    return jsonify({'message': 'password reset successful'}), 200
