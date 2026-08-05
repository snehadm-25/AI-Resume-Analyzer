# 🤖 AI Resume Analyzer

A full-stack AI-powered resume analysis tool that leverages **Google Gemini 1.5 Flash** to provide detailed feedback on resumes, ATS compatibility scores, skill gap analysis, and actionable improvement suggestions.

![AI Resume Analyzer](https://img.shields.io/badge/AI-Gemini%201.5%20Flash-blue?style=for-the-badge&logo=google)
![Flask](https://img.shields.io/badge/Backend-Flask-green?style=for-the-badge&logo=flask)
![React](https://img.shields.io/badge/Frontend-React-61DAFB?style=for-the-badge&logo=react)

---

## ✨ Features

- **🤖 AI-Powered Analysis** — Real Gemini 1.5 Flash integration with smart fallback for development
- **📊 Visual Score Rings** — Animated circular progress rings for Resume Score & ATS Score
- **🎯 Job Description Tailoring** — Paste a job description to get targeted gap analysis
- **📁 Drag & Drop Upload** — Intuitive drag-and-drop resume upload (PDF/DOCX)
- **📜 Resume History** — Sidebar showing previously uploaded resumes for quick re-analysis
- **🔐 JWT Authentication** — Secure register, login, and logout flow
- **💾 Persistent Storage** — Local JSON-backed mock database (no MongoDB required for dev)
- **📧 Registration Emails** — Simulated welcome emails printed on registration
- **🔔 Toast Notifications** — Elegant slide-in alerts for errors and success messages
- **🌙 Dark Mode UI** — Premium glassmorphism-inspired dark design

---

## 🖼️ Screenshots

| Landing Page | Dashboard |
|---|---|
| Premium dark hero with animated gradients | Drag-drop upload, score rings & analysis cards |

---

## 🛠️ Tech Stack

### Backend
| Tech | Purpose |
|---|---|
| Python / Flask | REST API server |
| Werkzeug | Password hashing |
| PyJWT | JWT authentication |
| Google Gemini API | AI resume analysis |
| PyPDF2 / python-docx | Resume text extraction |
| MockDB (JSON) | Dev-mode persistent storage |

### Frontend
| Tech | Purpose |
|---|---|
| React 18 | UI framework |
| React Router v6 | Client-side routing |
| Axios | HTTP client |
| Tailwind CSS | Utility-first styling |
| Vite | Build tool & dev server |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- Node.js 18+
- A [Google Gemini API Key](https://aistudio.google.com/app/apikey) *(optional — app works without it using smart mock data)*

### 1. Clone the repository
```bash
git clone https://github.com/snehadm-25/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

### 2. Backend Setup
```bash
cd backend

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\activate      # Windows
# source venv/bin/activate   # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
copy .env.example .env       # Windows
# cp .env.example .env       # Mac/Linux
```

Edit `backend/.env`:
```env
JWT_SECRET=your-super-secret-jwt-key
GEMINI_API_KEY=your-gemini-api-key   # Optional — leave blank for mock AI
```

Start the backend:
```bash
python -m flask --app app.py run --port 5000
```

### 3. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Start the dev server
npm run dev
```

Open **http://localhost:5173** in your browser.

---

## 📂 Project Structure

```
AI-Resume-Analyzer/
├── backend/
│   ├── app.py                  # Flask app factory
│   ├── mock_db.py              # JSON-backed dev database
│   ├── controllers/
│   │   ├── auth_controller.py
│   │   ├── resume_controller.py
│   │   └── profile_controller.py
│   ├── routes/
│   │   ├── auth.py
│   │   ├── resume.py
│   │   └── profile.py
│   ├── services/
│   │   ├── gemini_service.py   # Gemini AI integration
│   │   ├── email_service.py    # Email notifications
│   │   └── parser_service.py   # PDF/DOCX text extraction
│   ├── middleware/
│   │   └── auth_middleware.py  # JWT verification
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Landing.jsx
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   └── Profile.jsx
│   │   ├── components/
│   │   │   └── Navbar.jsx
│   │   ├── context/
│   │   │   ├── AuthContext.jsx
│   │   │   └── ToastContext.jsx
│   │   └── services/
│   │       ├── api.js
│   │       ├── authService.js
│   │       └── resumeService.js
│   └── package.json
│
└── README.md
```

---

## 🔑 API Endpoints

### Auth
| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/auth/register` | Register a new user |
| `POST` | `/api/auth/login` | Log in and get JWT token |

### Resume
| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/resume/upload` | Upload a resume file |
| `POST` | `/api/resume/analyze` | Analyze a resume with Gemini AI |
| `GET` | `/api/resume/history` | Get user's resume history |

### Profile
| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/profile` | Get current user profile |
| `PUT` | `/api/profile` | Update profile details |
| `DELETE` | `/api/profile` | Delete account |

---

## 🧠 AI Analysis Output

When a resume is analyzed, Gemini returns a structured JSON with:

```json
{
  "resume_score": 82,
  "ats_score": 74,
  "summary_review": "Strong experience in ...",
  "missing_skills": ["Docker", "Kubernetes"],
  "strengths": ["Clear impact statements", "Strong academic background"],
  "suggestions": [
    "Add quantifiable achievements",
    "Include a professional summary",
    "..."
  ]
}
```

---

## 🔒 Environment Variables

| Variable | Required | Description |
|---|---|---|
| `JWT_SECRET` | ✅ Yes | Secret key for signing JWT tokens |
| `GEMINI_API_KEY` | ❌ Optional | Google Gemini API key for real AI analysis |
| `MONGO_URI` | ❌ Optional | MongoDB URI (uses local JSON file if not set) |

---

## 🌐 Deployment

The app is ready for deployment:
- **Backend**: Deploy to [Render](https://render.com), [Railway](https://railway.app), or [Fly.io](https://fly.io)
- **Frontend**: Deploy to [Vercel](https://vercel.com) or [Netlify](https://netlify.com)
- **Database**: Use [MongoDB Atlas](https://www.mongodb.com/cloud/atlas) by setting `MONGO_URI` in your backend `.env`

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👩‍💻 Author

**Sneha D M** — [@snehadm-25](https://github.com/snehadm-25)

> Built with ❤️ using Flask, React, and Google Gemini AI
