from fastapi import FastAPI, UploadFile, File, HTTPException
from app.pdf_reader import extract_text_from_pdf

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

    content = await file.read()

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