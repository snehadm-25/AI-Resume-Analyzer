import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
from pymongo import MongoClient

from mock_db import MockDB

load_dotenv()

MONGO_URI = os.getenv('MONGO_URI')
client = None
db = None
if MONGO_URI:
    try:
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        client.admin.command('ping')
        db = client.get_database()
    except Exception as exc:
        client = None
        db = None
        print(f'Warning: MongoDB connection failed: {exc}')

if db is None:
    print('Warning: Using in-memory Mock Database. All data will be lost on restart.')
    db = MockDB()
def create_app():
    app = Flask(__name__)
    app.config['JSON_SORT_KEYS'] = False
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

    CORS(app)

    # attach db to app
    app.db = db

    from routes.auth import auth_bp
    from routes.resume import resume_bp
    from routes.profile import profile_bp
    from routes.google_auth import google_auth_bp
    from routes.password import password_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(google_auth_bp, url_prefix='/api/auth')
    app.register_blueprint(password_bp, url_prefix='/api/auth')
    app.register_blueprint(resume_bp, url_prefix='/api/resume')
    app.register_blueprint(profile_bp, url_prefix='/api/profile')

    @app.route('/api/health')
    def health():
        return {'status': 'ok'}

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)))
