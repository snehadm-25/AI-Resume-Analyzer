import os
import jwt
import datetime

JWT_SECRET = os.getenv('JWT_SECRET', 'change-me')

def encode(payload, exp_days=7):
    p = payload.copy()
    p['exp'] = datetime.datetime.utcnow() + datetime.timedelta(days=exp_days)
    return jwt.encode(p, JWT_SECRET, algorithm='HS256')

def decode(token):
    try:
        return jwt.decode(token, JWT_SECRET, algorithms=['HS256'])
    except Exception:
        return None
