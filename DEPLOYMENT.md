# Deployment outline
- Frontend: deploy `frontend` to Vercel or Netlify; build command `npm run build`, output `dist`.
- Backend: deploy `backend` to Render/Railway; start command `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
- Configure CORS for the deployed frontend origin.
- Before real use, add secure auth, database persistence, safe resume storage, privacy controls, rate limits, and isolated code execution.
- Never put private API keys in `VITE_` variables; browser variables are public.
