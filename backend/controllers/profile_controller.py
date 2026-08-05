from flask import jsonify, request
from werkzeug.security import generate_password_hash
import datetime


def get_profile(app):
    user = request.user
    return jsonify({
        'email': user['email'],
        'name': user.get('name', ''),
        'created_at': user.get('created_at')
    }), 200


def update_profile(data, app):
    user = request.user
    updates = {}
    if data.get('name'):
        updates['name'] = data['name']
    if data.get('password'):
        updates['password'] = generate_password_hash(data['password'])
    if not updates:
        return jsonify({'error': 'no updates provided'}), 400

    app.db['users'].update_one({'_id': user['_id']}, {'$set': updates})
    return jsonify({'message': 'profile updated'}), 200


def delete_account(app):
    user = request.user
    app.db['users'].delete_one({'_id': user['_id']})
    app.db['resumes'].delete_many({'user_id': user['_id']})
    app.db['analysis'].delete_many({'user_id': user['_id']})
    return jsonify({'message': 'account deleted'}), 200
