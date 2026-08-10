# Document Summarizer

A document summarization app with a FastAPI backend and React frontend.

## Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

Create `backend/.env` with your Gemini API key:

```env
GOOGLE_API_KEY=your_api_key
GEMINI_MODEL=google_genai:gemini-3.5-flash
```

## Frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend expects the backend at `http://localhost:8000/api`.
