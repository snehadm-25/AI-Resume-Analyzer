# Deployment Guide

- Frontend: Deploy `frontend` directory to Vercel. Set `VITE_API_URL` to backend URL.
- Backend: Deploy `backend` to Render (or any provider); ensure env vars from `.env.example` are set. Use `gunicorn app:app` as start command.
- MongoDB: Use MongoDB Atlas and set `MONGO_URI`.
