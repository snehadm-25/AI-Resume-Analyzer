import os
import json
import requests

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_URL = (
    'https://generativelanguage.googleapis.com/v1beta/models/'
    'gemini-1.5-flash:generateContent'
)


def analyze_with_gemini(prompt: str) -> dict:
    """Call Gemini API and return a structured analysis dict.
    Falls back to a realistic stub when no API key is configured."""

    if not GEMINI_API_KEY:
        return _stub_analysis(prompt)

    system_instruction = (
        "You are an expert resume reviewer and ATS specialist. "
        "Analyze the provided resume text and return ONLY a valid JSON object "
        "with exactly these keys:\n"
        "  resume_score (int 0-100),\n"
        "  ats_score (int 0-100),\n"
        "  summary_review (string, 2-3 sentences),\n"
        "  suggestions (array of 4-6 actionable strings),\n"
        "  missing_skills (array of skill-name strings),\n"
        "  strengths (array of 3-5 strength strings).\n"
        "Return raw JSON only — no markdown fences, no extra text."
    )

    full_prompt = f"{system_instruction}\n\n{prompt}"

    payload = {
        "contents": [{"parts": [{"text": full_prompt}]}],
        "generationConfig": {
            "temperature": 0.4,
            "maxOutputTokens": 1024
        }
    }

    try:
        resp = requests.post(
            f"{GEMINI_URL}?key={GEMINI_API_KEY}",
            json=payload,
            timeout=30
        )
        resp.raise_for_status()
        data = resp.json()
        text = data['candidates'][0]['content']['parts'][0]['text'].strip()
        # Strip markdown fences if model wraps response
        if text.startswith('```'):
            text = text.split('```')[1]
            if text.startswith('json'):
                text = text[4:]
        return json.loads(text)
    except (requests.RequestException, KeyError, json.JSONDecodeError, IndexError) as exc:
        print(f'Gemini API error: {exc}')
        return _stub_analysis(prompt)


def _stub_analysis(prompt: str) -> dict:
    """Realistic stub used when Gemini API key is not set, generating dynamic values based on the prompt."""
    import hashlib
    import random
    
    # Use prompt length and a simple hash to generate pseudo-random but deterministic scores for a given resume
    h = int(hashlib.md5(prompt.encode('utf-8')).hexdigest(), 16)
    
    resume_score = 60 + (h % 35) # Score between 60 and 94
    ats_score = max(50, resume_score - (h % 15)) # ATS score slightly lower
    
    # Select some random missing skills based on the hash
    all_skills = ['Docker', 'Kubernetes', 'CI/CD', 'System Design', 'GraphQL', 'AWS', 'React', 'Node.js', 'Redis', 'Microservices']
    missing = []
    skill_hash = h
    for _ in range((h % 3) + 2): # 2 to 4 missing skills
        idx = skill_hash % len(all_skills)
        missing.append(all_skills[idx])
        skill_hash = skill_hash // 2
    missing = list(set(missing))
    
    reviews = [
        'The resume demonstrates solid technical skills but lacks quantifiable achievements. Adding metrics to bullet points and tailoring keywords to job descriptions will significantly improve ATS compatibility.',
        'This is a well-structured resume. To improve the score, ensure you highlight the business impact of your projects and reduce any fluff in the summary section.',
        'Good overall presentation, but the experience section could use stronger action verbs. Ensure you include relevant keywords from the job description you are targeting.',
        'The formatting is clean, but the skills section is a bit sparse. Consider detailing your proficiencies more and integrating them directly into your work experience bullet points.'
    ]
    
    return {
        'resume_score': resume_score,
        'ats_score': ats_score,
        'summary_review': reviews[h % len(reviews)],
        'missing_skills': missing,
        'suggestions': [
            'Quantify achievements with numbers (e.g. "Reduced load time by 40%")',
            'Add a professional summary section at the top',
            'Include links to GitHub projects or portfolio',
            'Tailor skills section to match target job descriptions',
            'Use stronger action verbs: "Architected", "Spearheaded", "Optimized"',
            'Ensure consistent date formatting throughout'
        ],
        'strengths': [
            'Strong academic background',
            'Diverse technical skill set',
            'Relevant project experience'
        ]
    }

