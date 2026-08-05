import os
import json
import datetime
from flask import jsonify
from services.parser_service import parse_resume
from services.gemini_service import analyze_with_gemini


def handle_upload(path, app, user=None):
    parsed = parse_resume(path)
    doc = {
        'file_path': path,
        'file_name': os.path.basename(path),
        'parsed': parsed,
        'user_id': user['_id'] if user else None,
        'created_at': datetime.datetime.utcnow().isoformat()
    }
    res = app.db['resumes'].insert_one(doc)
    return jsonify({'resume_id': str(res.inserted_id), 'parsed': parsed}), 201


def analyze_resume(resume_id, app, user=None, job_description=None):
    from bson import ObjectId
    query = {'_id': ObjectId(resume_id)}
    if user:
        query['user_id'] = user['_id']

    doc = app.db['resumes'].find_one(query)
    if not doc:
        return jsonify({'error': 'resume not found'}), 404

    parsed = doc.get('parsed', {})

    # Build a rich prompt including job description if provided
    prompt_parts = [f"Resume Data:\n{json.dumps(parsed, indent=2)}"]
    if job_description:
        prompt_parts.append(
            f"\nTarget Job Description:\n{job_description}\n"
            "Pay special attention to skills and keywords in the job description "
            "that are missing from the resume."
        )

    analysis = analyze_with_gemini('\n'.join(prompt_parts))

    app.db['analysis'].insert_one({
        'resume_id': doc['_id'],
        'user_id': user['_id'] if user else None,
        'analysis': analysis,
        'created_at': datetime.datetime.utcnow().isoformat()
    })

    return jsonify({'analysis': analysis}), 200


def get_resume_history(app, user):
    """Return list of resumes uploaded by the user."""
    resumes = app.db['resumes'].find({'user_id': user['_id']})
    result = []
    for r in resumes:
        result.append({
            'resume_id': str(r['_id']),
            'file_name': r.get('file_name', 'resume'),
            'created_at': r.get('created_at', ''),
            'skills_count': len(r.get('parsed', {}).get('skills', []))
        })
    # Sort newest first
    result.sort(key=lambda x: x['created_at'], reverse=True)
    return jsonify({'history': result}), 200
