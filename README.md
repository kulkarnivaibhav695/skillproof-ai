# SkillProof AI — Student Skill Platform v2

This starter follows the requested flow: Welcome → Login/Sign up → Resume upload or builder → Skill review → Personalized assessment → MCQs → Expected output + logic → Results → Dashboard, history, growth graph and performance-based practice suggestions.

## Run locally
Requirements: Node.js 18+ and Python 3.11+.

Frontend:
```powershell
cd frontend
npm install
npm run dev
```
Open the localhost URL printed by Vite, usually http://localhost:5173.

Backend (second terminal, optional for exploring the frontend demo):
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```
API docs: http://127.0.0.1:8000/docs

If PowerShell blocks activation:
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

## Scope and limitations
This is a working interactive starter/demo, not a production AI service. Demo account and attempt data are saved in browser localStorage. Resume upload only records the chosen filename; it does not upload or parse file contents. Scoring is a transparent demo rubric and does not execute submitted code. The backend has sample health, skills, assessment, and recommendation endpoints. Production needs secure authentication, PostgreSQL persistence, actual PDF/DOCX parsing, validated questions/reference solutions, a stronger logic rubric, AI integration, and an isolated code-execution sandbox. Do not store real sensitive student data in this demo.

## Public link
localhost works only on your computer. Deploy frontend (Vercel/Netlify) and backend (Render/Railway), configure CORS and a production database/auth, then share the deployed frontend URL.
