from io import BytesIO
from pathlib import Path

from fastapi import UploadFile
from pypdf import PdfReader
from docx import Document


class UnsupportedDocumentError(ValueError):
    pass


async def parse_document(file: UploadFile) -> str:
    contents = await file.read()
    extension = Path(file.filename or "").suffix.lower()

    if extension == ".txt":
        return _read_text(contents)

    if extension == ".pdf":
        return _read_pdf(contents)

    if extension == ".docx":
        return _read_docx(contents)

    raise UnsupportedDocumentError("Only .txt, .pdf, and .docx files are supported.")


def _read_text(contents: bytes) -> str:
    try:
        text = contents.decode("utf-8")
    except UnicodeDecodeError:
        text = contents.decode("latin-1")
    return _clean_text(text)


def _read_pdf(contents: bytes) -> str:
    reader = PdfReader(BytesIO(contents))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    return _clean_text(text)


def _read_docx(contents: bytes) -> str:
    document = Document(BytesIO(contents))
    text = "\n".join(paragraph.text for paragraph in document.paragraphs)
    return _clean_text(text)


def _clean_text(text: str) -> str:
    cleaned = "\n".join(line.strip() for line in text.splitlines() if line.strip())
    if not cleaned:
        raise ValueError("No readable text was found in the uploaded document.")
    return cleaned
