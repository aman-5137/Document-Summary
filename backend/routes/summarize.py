from fastapi import APIRouter, File, HTTPException, UploadFile

from services.document_parser import UnsupportedDocumentError, parse_document
from services.summarizer import summarize_document


router = APIRouter(tags=["summarize"])


@router.post("/summarize")
async def summarize(file: UploadFile = File(...)):
    try:
        text = await parse_document(file)
        summary = summarize_document(text)
    except UnsupportedDocumentError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return {
        "filename": file.filename,
        "summary": summary,
    }
