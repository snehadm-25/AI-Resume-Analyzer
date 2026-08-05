from flask import Blueprint, request, current_app
from controllers.google_auth_controller import google_sign_in

google_auth_bp = Blueprint('google_auth', __name__)

@google_auth_bp.route('/google', methods=['POST'])
def google_auth():
    data = request.get_json() or {}
    return google_sign_in(data, current_app)
