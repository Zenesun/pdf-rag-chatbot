from fastapi import FastAPI, UploadFile, File, HTTPException
from app.pdf_reader import extract_text_from_pdf, has_extractable_text
from app.text_splitter import split_text_into_chunks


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

    if not has_extractable_text(extracted_pages):
        raise HTTPException(
            status_code=422,
            detail="No text found in this PDF. It may be a scanned document, which is not supported yet."
        )

    chunks = split_text_into_chunks(extracted_pages)

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size": len(content),
        "pages": len(extracted_pages),
        "chunks": len(chunks),
        "extracted_text": extracted_pages,
        "message": "PDF uploaded and processed successfully!"
    }