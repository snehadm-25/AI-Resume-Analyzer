from flask import Blueprint, request, current_app
from controllers.profile_controller import get_profile, update_profile, delete_account
from middleware.auth_middleware import auth_required

profile_bp = Blueprint('profile', __name__)

@profile_bp.route('', methods=['GET'])
@auth_required
def profile():
    return get_profile(current_app)

@profile_bp.route('', methods=['PUT'])
@auth_required
def update():
    data = request.get_json() or {}
    return update_profile(data, current_app)

@profile_bp.route('', methods=['DELETE'])
@auth_required
def delete():
    return delete_account(current_app)
