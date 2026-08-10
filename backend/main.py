from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.summarize import router as summarize_router


app = FastAPI(title="Document Summarizer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(summarize_router, prefix="/api")


@app.get("/")
def health_check():
    return {"status": "ok", "service": "document-summarizer"}
