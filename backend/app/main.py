from fastapi import FastAPI, UploadFile, File, HTTPException
from app.pdf_reader import extract_text_from_pdf

MAX_FILE_SIZE_MB = 10   # keep in sync with maxUploadSize in frontend/.streamlit/config.toml
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024

app = FastAPI(
    title="PDF RAG Chatbot",
    description="A simple chatbot for asking questions about PDF documents.",
    version="0.1.0"
)


@app.get("/")
def root():
    return {"message": "PDF RAG Chatbot API is running!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/upload")
async def upload_pdf(file: UploadFile):
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    content = await file.read(MAX_FILE_SIZE_BYTES + 1)

    if len(content) > MAX_FILE_SIZE_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"File is too large. Maximum size is {MAX_FILE_SIZE_MB} MB."
        )

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file."
        )

    extracted_pages = extract_text_from_pdf(content)

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size": len(content),
        "pages": len(extracted_pages),
        "extracted_text": extracted_pages,
        "message": "PDF uploaded and processed successfully!"
    }