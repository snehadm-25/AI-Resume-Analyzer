from flask import Blueprint, request, current_app
from controllers.password_controller import forgot_password, reset_password

password_bp = Blueprint('password', __name__)

@password_bp.route('/forgot', methods=['POST'])
def forgot():
    data = request.get_json() or {}
    return forgot_password(data, current_app)

@password_bp.route('/reset', methods=['POST'])
def reset():
    data = request.get_json() or {}
    return reset_password(data, current_app)
