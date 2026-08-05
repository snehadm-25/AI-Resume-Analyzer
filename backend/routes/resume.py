import os
from flask import Blueprint, request, current_app, jsonify
from werkzeug.utils import secure_filename
from controllers.resume_controller import handle_upload, analyze_resume, get_resume_history
from middleware.auth_middleware import auth_required

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), '..', 'uploads')
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

resume_bp = Blueprint('resume', __name__)


@resume_bp.route('/upload', methods=['POST'])
@auth_required
def upload():
    if 'file' not in request.files:
        return jsonify({'error': 'no file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'no selected file'}), 400
    filename = secure_filename(file.filename)
    path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(path)
    return handle_upload(path, current_app, request.user)


@resume_bp.route('/analyze', methods=['POST'])
@auth_required
def analyze():
    data = request.get_json() or {}
    resume_id = data.get('resume_id')
    if not resume_id:
        return jsonify({'error': 'resume_id required'}), 400
    job_description = data.get('job_description', None)
    return analyze_resume(resume_id, current_app, request.user, job_description)


@resume_bp.route('/history', methods=['GET'])
@auth_required
def history():
    return get_resume_history(current_app, request.user)
