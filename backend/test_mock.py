import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from mock_db import MockDB
from controllers.auth_controller import register_user
from flask import Flask

app = Flask(__name__)
app.db = MockDB()

with app.app_context():
    try:
        data = {'email': 'test@example.com', 'password': 'password123', 'name': 'Test User'}
        response, status = register_user(data, app)
        print(f"Status: {status}, Response: {response.get_json()}")
    except Exception as e:
        import traceback
        traceback.print_exc()
