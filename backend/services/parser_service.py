import os
import re
import pdfplumber
import fitz  # PyMuPDF
from docx import Document

KNOWN_SKILLS = [
    'Python', 'Java', 'JavaScript', 'TypeScript', 'C', 'C++', 'C#', 'SQL', 'MySQL',
    'PostgreSQL', 'MongoDB', 'HTML', 'CSS', 'React', 'Node.js', 'Flask', 'Django',
    'FastAPI', 'TensorFlow', 'PyTorch', 'NumPy', 'Pandas', 'Scikit-learn', 'Keras',
    'Machine Learning', 'Deep Learning', 'AI', 'NLP', 'Computer Vision',
    'Docker', 'Kubernetes', 'AWS', 'Azure', 'GCP', 'Git', 'GitHub', 'Linux',
    'REST', 'API', 'GraphQL', 'Spark', 'Hadoop', 'Tableau', 'Power BI',
    'Excel', 'R', 'MATLAB', 'Bash', 'PowerShell', 'Swift', 'Kotlin', 'Go',
    'DSA', 'Operating System', 'Bootstrap', 'SQLite', 'gTTS', 'Tkinter',
    'Generative AI', 'PyMuPDF', 'PyPDF2', 'Jupyter', 'Google Colab',
    'Transformers', 'OpenAI', 'Gemini', 'LangChain'
]

EDUCATION_KEYWORDS = [
    'bachelor', 'b.e', 'b.tech', 'master', 'm.tech', 'm.e', 'mba', 'phd',
    'diploma', 'engineering', 'university', 'college', 'institute', 'school',
    'degree', 'cgpa', 'gpa', 'score', 'percentage', 'pre-university', 'secondary'
]

EXPERIENCE_KEYWORDS = [
    'internship', 'intern', 'worked', 'experience', 'employed', 'role',
    'developer', 'engineer', 'analyst', 'manager', 'designed', 'developed',
    'built', 'led', 'managed', 'responsible'
]


def parse_resume(path: str) -> dict:
    text = ''
    try:
        if path.lower().endswith('.pdf'):
            try:
                with pdfplumber.open(path) as pdf:
                    for page in pdf.pages:
                        text += page.extract_text() or ''
            except Exception:
                doc = fitz.open(path)
                for page in doc:
                    text += page.get_text()
        elif path.lower().endswith('.docx'):
            doc = Document(path)
            for p in doc.paragraphs:
                text += p.text + '\n'
    except Exception as e:
        return {'error': 'parsing_failed', 'detail': str(e)}

    # Extract emails
    emails = list(set(re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', text)))

    # Extract phone numbers
    phones = list(set(re.findall(r'[\+\(]?[0-9][0-9\s\-\(\)]{7,}[0-9]', text)))
    phones = [p.strip() for p in phones if len(re.sub(r'\D', '', p)) >= 7]

    # Extract skills by matching known skills (case-insensitive)
    text_lower = text.lower()
    skills = [s for s in KNOWN_SKILLS if s.lower() in text_lower]

    # Extract education lines
    education = []
    for line in text.splitlines():
        if any(kw in line.lower() for kw in EDUCATION_KEYWORDS):
            line = line.strip()
            if line and len(line) > 5:
                education.append(line)
    education = list(dict.fromkeys(education))[:8]  # deduplicate, limit to 8

    # Extract experience lines
    experience = []
    for line in text.splitlines():
        if any(kw in line.lower() for kw in EXPERIENCE_KEYWORDS):
            line = line.strip()
            if line and len(line) > 10:
                experience.append(line)
    experience = list(dict.fromkeys(experience))[:8]

    parsed = {
        'full_text': text,
        'emails': emails,
        'phones': phones,
        'skills': skills,
        'education': education,
        'experience': experience
    }
    return parsed
